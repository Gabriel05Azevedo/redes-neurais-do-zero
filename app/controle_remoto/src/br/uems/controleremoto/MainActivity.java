package br.uems.controleremoto;

import android.Manifest;
import android.app.Activity;
import android.app.AlertDialog;
import android.bluetooth.BluetoothAdapter;
import android.bluetooth.BluetoothDevice;
import android.bluetooth.BluetoothSocket;
import android.content.DialogInterface;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.View;
import android.view.WindowInsets;
import android.widget.Button;
import android.widget.GridLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.SeekBar;
import android.widget.TextView;

import java.io.IOException;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.UUID;

/**
 * Controle remoto para Arduino por Bluetooth (módulo HC-05 / HC-06 ou ESP32).
 *
 * Protocolo: cada comando é um caractere enviado pela porta serial Bluetooth.
 *   F frente   B ré   L esquerda   R direita   S parar
 *   G frente-esquerda   I frente-direita   H ré-esquerda   J ré-direita
 *   0 a 9 velocidade   W/w luz liga/desliga   V/v buzina liga/desliga
 *
 * Enquanto um botão de direção fica apertado, o comando é repetido a cada
 * 150 ms. Assim o Arduino pode parar sozinho se o sinal sumir (veja o sketch
 * carrinho_bluetooth.ino, que para após 500 ms sem comandos).
 */
public class MainActivity extends Activity {

    // UUID padrão do perfil de porta serial (SPP), usado pelo HC-05 e HC-06.
    private static final UUID SPP = UUID.fromString("00001101-0000-1000-8000-00805F9B34FB");
    private static final int PEDIDO_PERMISSAO = 1, PEDIDO_LIGAR_BT = 2;
    private static final long REPETIR_MS = 150;

    private static final int PETROLEO = 0xFF0F4C5C, NOITE = 0xFF0A1A1E, PAINEL = 0xFF112A30,
            AMBAR = 0xFFF2A541, TINTA = 0xFFE3F1EE, SUAVE = 0xFFA3C2BD, VERDE = 0xFF5FD3A8;

    private final Handler ui = new Handler(Looper.getMainLooper());
    private BluetoothAdapter adaptador;
    private BluetoothSocket soquete;
    private OutputStream saida;
    private volatile boolean conectado;

    private TextView estado, ultimo;
    private Button botaoConectar;
    private char repetindo = 0;
    private boolean luz;

    private final Runnable repetir = new Runnable() {
        @Override public void run() {
            if (repetindo != 0) {
                enviar(repetindo);
                ui.postDelayed(this, REPETIR_MS);
            }
        }
    };

    @Override
    protected void onCreate(Bundle salvo) {
        super.onCreate(salvo);
        adaptador = BluetoothAdapter.getDefaultAdapter();
        setContentView(montarTela());
        atualizarEstado();
    }

    // ---------- tela ----------

    private View montarTela() {
        final LinearLayout raiz = new LinearLayout(this);
        raiz.setOrientation(LinearLayout.VERTICAL);
        raiz.setBackgroundColor(NOITE);
        raiz.setPadding(dp(16), dp(16), dp(16), dp(16));

        // barra do topo
        LinearLayout topo = new LinearLayout(this);
        topo.setOrientation(LinearLayout.VERTICAL);
        topo.setPadding(dp(16), dp(14), dp(16), dp(14));
        topo.setBackground(fundo(PETROLEO, 16));
        TextView titulo = texto("Controle remoto", 22, TINTA, true);
        estado = texto("", 15, SUAVE, false);
        topo.addView(titulo);
        topo.addView(estado);
        botaoConectar = botao("Conectar", AMBAR, 0xFF2A1800);
        botaoConectar.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                if (conectado) desconectar(); else escolherAparelho();
            }
        });
        LinearLayout.LayoutParams lpBotao = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(52));
        lpBotao.topMargin = dp(10);
        topo.addView(botaoConectar, lpBotao);
        raiz.addView(topo);

        // direcional 3 x 3
        GridLayout grade = new GridLayout(this);
        grade.setColumnCount(3);
        grade.setRowCount(3);
        String[] rotulos = {"◤", "▲", "◥", "◀", "■", "▶", "◣", "▼", "◢"};
        char[] comandos = {'G', 'F', 'I', 'L', 'S', 'R', 'H', 'B', 'J'};
        int lado = Math.min(getResources().getDisplayMetrics().widthPixels - dp(48), dp(330)) / 3;
        for (int i = 0; i < 9; i++) {
            boolean centro = i == 4, diagonal = i % 2 == 0 && !centro;
            Button b = botao(rotulos[i], centro ? AMBAR : (diagonal ? PAINEL : PETROLEO),
                    centro ? 0xFF2A1800 : TINTA);
            b.setTextSize(diagonal ? 22 : 30);
            b.setContentDescription(nomeDoComando(comandos[i]));
            ligarDirecao(b, comandos[i]);
            GridLayout.LayoutParams lp = new GridLayout.LayoutParams();
            lp.width = lado - dp(8);
            lp.height = lado - dp(8);
            lp.setMargins(dp(4), dp(4), dp(4), dp(4));
            grade.addView(b, lp);
        }
        LinearLayout.LayoutParams lpGrade = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        lpGrade.gravity = Gravity.CENTER_HORIZONTAL;
        lpGrade.topMargin = dp(18);
        raiz.addView(grade, lpGrade);

        // velocidade
        final TextView rotuloVel = texto("Velocidade: 7", 16, TINTA, false);
        rotuloVel.setPadding(0, dp(18), 0, dp(4));
        raiz.addView(rotuloVel);
        SeekBar vel = new SeekBar(this);
        vel.setMax(9);
        vel.setProgress(7);
        vel.setMinimumHeight(dp(44));
        vel.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            @Override public void onProgressChanged(SeekBar s, int p, boolean doUsuario) {
                rotuloVel.setText("Velocidade: " + p);
                if (doUsuario) enviar((char) ('0' + p));
            }
            @Override public void onStartTrackingTouch(SeekBar s) {}
            @Override public void onStopTrackingTouch(SeekBar s) {}
        });
        raiz.addView(vel, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(44)));

        // luz e buzina
        LinearLayout extras = new LinearLayout(this);
        extras.setOrientation(LinearLayout.HORIZONTAL);
        final Button bLuz = botao("Luz: desligada", PAINEL, TINTA);
        bLuz.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                luz = !luz;
                enviar(luz ? 'W' : 'w');
                bLuz.setText(luz ? "Luz: ligada" : "Luz: desligada");
            }
        });
        Button bBuzina = botao("Buzina", PAINEL, TINTA);
        bBuzina.setOnTouchListener(new View.OnTouchListener() {
            @Override public boolean onTouch(View v, MotionEvent e) {
                if (e.getAction() == MotionEvent.ACTION_DOWN) { enviar('V'); v.setPressed(true); }
                else if (e.getAction() == MotionEvent.ACTION_UP || e.getAction() == MotionEvent.ACTION_CANCEL) {
                    enviar('v'); v.setPressed(false);
                }
                return true;
            }
        });
        LinearLayout.LayoutParams metade = new LinearLayout.LayoutParams(0, dp(52), 1);
        metade.setMargins(0, 0, dp(6), 0);
        extras.addView(bLuz, metade);
        LinearLayout.LayoutParams metade2 = new LinearLayout.LayoutParams(0, dp(52), 1);
        metade2.setMargins(dp(6), 0, 0, 0);
        extras.addView(bBuzina, metade2);
        LinearLayout.LayoutParams lpExtras = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        lpExtras.topMargin = dp(12);
        raiz.addView(extras, lpExtras);

        // último comando: mostra o protocolo para quem está aprendendo
        ultimo = texto("Último comando: —", 14, SUAVE, false);
        ultimo.setTypeface(Typeface.MONOSPACE);
        ultimo.setPadding(0, dp(14), 0, 0);
        raiz.addView(ultimo);
        TextView ajuda = texto("Cada botão envia uma letra pela serial Bluetooth. "
                + "F frente · B ré · L esquerda · R direita · S parar · 0–9 velocidade. "
                + "Pareie o módulo HC-05 nas configurações do Android antes de conectar (senha comum: 1234).",
                13, SUAVE, false);
        ajuda.setPadding(0, dp(6), 0, 0);
        raiz.addView(ajuda);

        ScrollView rolagem = new ScrollView(this);
        rolagem.setBackgroundColor(NOITE);
        rolagem.setFillViewport(true);
        rolagem.addView(raiz);
        // respeita a barra de status e a de navegação (Android 15 desenha a tela inteira)
        rolagem.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
            @Override public WindowInsets onApplyWindowInsets(View v, WindowInsets in) {
                v.setPadding(in.getSystemWindowInsetLeft(), in.getSystemWindowInsetTop(),
                        in.getSystemWindowInsetRight(), in.getSystemWindowInsetBottom());
                return in.consumeSystemWindowInsets();
            }
        });
        return rolagem;
    }

    private void ligarDirecao(final Button b, final char cmd) {
        b.setOnTouchListener(new View.OnTouchListener() {
            @Override public boolean onTouch(View v, MotionEvent e) {
                switch (e.getAction()) {
                    case MotionEvent.ACTION_DOWN:
                        v.setPressed(true);
                        ui.removeCallbacks(repetir);
                        if (cmd == 'S') { repetindo = 0; enviar('S'); }
                        else { repetindo = cmd; repetir.run(); }
                        return true;
                    case MotionEvent.ACTION_UP:
                    case MotionEvent.ACTION_CANCEL:
                        v.setPressed(false);
                        if (repetindo == cmd) {
                            repetindo = 0;
                            ui.removeCallbacks(repetir);
                            enviar('S');
                        }
                        if (e.getAction() == MotionEvent.ACTION_UP) v.performClick();
                        return true;
                }
                return false;
            }
        });
    }

    private TextView texto(String s, int sp, int cor, boolean negrito) {
        TextView t = new TextView(this);
        t.setText(s);
        t.setTextSize(sp);
        t.setTextColor(cor);
        if (negrito) t.setTypeface(Typeface.DEFAULT_BOLD);
        return t;
    }

    private Button botao(String s, int corFundo, int corTexto) {
        Button b = new Button(this);
        b.setText(s);
        b.setAllCaps(false);
        b.setTextSize(16);
        b.setTextColor(corTexto);
        b.setBackground(fundo(corFundo, 14));
        return b;
    }

    private GradientDrawable fundo(int cor, int raio) {
        GradientDrawable g = new GradientDrawable();
        g.setColor(cor);
        g.setCornerRadius(dp(raio));
        return g;
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    private static String nomeDoComando(char c) {
        switch (c) {
            case 'F': return "Frente";
            case 'B': return "Ré";
            case 'L': return "Esquerda";
            case 'R': return "Direita";
            case 'G': return "Frente e esquerda";
            case 'I': return "Frente e direita";
            case 'H': return "Ré e esquerda";
            case 'J': return "Ré e direita";
            default: return "Parar";
        }
    }

    private void atualizarEstado() {
        if (adaptador == null) {
            estado.setText("Este aparelho não tem Bluetooth.");
            botaoConectar.setEnabled(false);
        } else if (conectado) {
            estado.setText("Conectado");
            estado.setTextColor(VERDE);
            botaoConectar.setText("Desconectar");
        } else {
            estado.setText("Desconectado");
            estado.setTextColor(SUAVE);
            botaoConectar.setText("Conectar");
        }
    }

    // ---------- Bluetooth ----------

    private boolean temPermissao() {
        if (Build.VERSION.SDK_INT < 31) return true;
        if (checkSelfPermission(Manifest.permission.BLUETOOTH_CONNECT) == PackageManager.PERMISSION_GRANTED)
            return true;
        requestPermissions(new String[]{Manifest.permission.BLUETOOTH_CONNECT}, PEDIDO_PERMISSAO);
        return false;
    }

    @Override
    public void onRequestPermissionsResult(int pedido, String[] perms, int[] res) {
        if (pedido == PEDIDO_PERMISSAO) {
            if (res.length > 0 && res[0] == PackageManager.PERMISSION_GRANTED) escolherAparelho();
            else estado.setText("Sem permissão para usar o Bluetooth.");
        }
    }

    @Override
    protected void onActivityResult(int pedido, int resultado, Intent dados) {
        if (pedido == PEDIDO_LIGAR_BT && resultado == RESULT_OK) escolherAparelho();
    }

    @SuppressWarnings("MissingPermission")
    private void escolherAparelho() {
        if (adaptador == null || !temPermissao()) return;
        if (!adaptador.isEnabled()) {
            startActivityForResult(new Intent(BluetoothAdapter.ACTION_REQUEST_ENABLE), PEDIDO_LIGAR_BT);
            return;
        }
        Set<BluetoothDevice> pareados = adaptador.getBondedDevices();
        if (pareados == null || pareados.isEmpty()) {
            new AlertDialog.Builder(this)
                    .setTitle("Nenhum aparelho pareado")
                    .setMessage("Ligue o Arduino, abra as configurações de Bluetooth do celular e pareie "
                            + "o módulo (costuma aparecer como HC-05; a senha costuma ser 1234 ou 0000).")
                    .setPositiveButton("Abrir configurações", new DialogInterface.OnClickListener() {
                        @Override public void onClick(DialogInterface d, int w) {
                            startActivity(new Intent(android.provider.Settings.ACTION_BLUETOOTH_SETTINGS));
                        }
                    })
                    .setNegativeButton("Fechar", null)
                    .show();
            return;
        }
        final List<BluetoothDevice> lista = new ArrayList<>(pareados);
        String[] nomes = new String[lista.size()];
        for (int i = 0; i < nomes.length; i++) {
            String n = lista.get(i).getName();
            nomes[i] = (n == null ? "Sem nome" : n) + "\n" + lista.get(i).getAddress();
        }
        new AlertDialog.Builder(this)
                .setTitle("Escolha o módulo do robô")
                .setItems(nomes, new DialogInterface.OnClickListener() {
                    @Override public void onClick(DialogInterface d, int i) { conectar(lista.get(i)); }
                })
                .setNegativeButton("Cancelar", null)
                .show();
    }

    @SuppressWarnings("MissingPermission")
    private void conectar(final BluetoothDevice aparelho) {
        estado.setText("Conectando…");
        botaoConectar.setEnabled(false);
        new Thread(new Runnable() { @Override public void run() {
            BluetoothSocket s = null;
            try {
                adaptador.cancelDiscovery();
                s = aparelho.createRfcommSocketToServiceRecord(SPP);
                s.connect();
                soquete = s;
                saida = s.getOutputStream();
                conectado = true;
                ui.post(new Runnable() { @Override public void run() { botaoConectar.setEnabled(true); atualizarEstado(); } });
            } catch (IOException | SecurityException erro) {
                if (s != null) try { s.close(); } catch (IOException ignorado) { }
                ui.post(new Runnable() { @Override public void run() {
                    botaoConectar.setEnabled(true);
                    atualizarEstado();
                    estado.setText("Não conectou. O módulo está ligado e pareado?");
                } });
            }
        } }).start();
    }

    private void desconectar() {
        repetindo = 0;
        ui.removeCallbacks(repetir);
        if (conectado) enviar('S');
        conectado = false;
        try { if (soquete != null) soquete.close(); } catch (IOException ignorado) { }
        soquete = null;
        saida = null;
        atualizarEstado();
    }

    private void enviar(char c) {
        ultimo.setText("Último comando: " + c + "  (" + descrever(c) + ")");
        final OutputStream o = saida;
        if (!conectado || o == null) return;
        try {
            o.write((byte) c);
        } catch (IOException erro) {
            conectado = false;
            atualizarEstado();
            estado.setText("A conexão caiu. Toque em Conectar.");
        }
    }

    private static String descrever(char c) {
        if (c >= '0' && c <= '9') return "velocidade " + c;
        switch (c) {
            case 'W': return "luz liga";
            case 'w': return "luz desliga";
            case 'V': return "buzina liga";
            case 'v': return "buzina desliga";
            default: return nomeDoComando(c).toLowerCase();
        }
    }

    @Override
    protected void onPause() {
        super.onPause();
        // saiu da tela: o robô para
        repetindo = 0;
        ui.removeCallbacks(repetir);
        if (conectado) enviar('S');
    }

    @Override
    protected void onDestroy() {
        desconectar();
        super.onDestroy();
    }
}
