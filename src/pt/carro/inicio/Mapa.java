package pt.carro.inicio;

import android.Manifest;
import android.app.Activity;
import android.content.*;
import android.content.pm.PackageManager;
import android.media.AudioManager;
import android.net.Uri;
import android.speech.tts.TextToSpeech;
import android.view.View;
import android.webkit.*;
import android.widget.*;
import java.util.Locale;
import java.util.regex.*;

/** O Norteo dentro do OnHorizon (estilo "Relógio e Norteo"). A voz e as regras são as da app do Norteo. */
final class Mapa {
  static final String SITIO = "luis331martins-cyber.github.io";
  static String endereco = "https://" + SITIO + "/norteo/";
  static final int MINIMO = 87; // versão do Chrome/WebView de que o mapa precisa
  static final String PONTE = "(function(){if(!window.speechSynthesis){"
      + "window.SpeechSynthesisUtterance=function(t){this.text=t};"
      + "window.speechSynthesis={getVoices:function(){return JSON.parse(AndroidVoz.vozes())},cancel:function(){AndroidVoz.calar()},speak:function(u){AndroidVoz.falar(String(u.text),u.voice?u.voice.name:'',u.rate||1)}}}"
      + "if(document.head&&!document.getElementById('apk')){var s=document.createElement('style');s.id='apk';s.textContent='#instalar{display:none!important}:root{--col:330px!important}';document.head.appendChild(s)}"
      // a janela começa com a pesquisa recolhida na lupa; se a abrires, fica como a deixaste
      + "try{if(localStorage.getItem('gps:mini')===null){localStorage.setItem('gps:mini','true');var p=document.getElementById('pega');if(p&&p.onclick)p.onclick()}}catch(e){}})()";

  /** A janela mede sempre 418 de altura para a página, seja qual for a densidade do rádio: é a medida em que o Norteo
      usa o arranjo dos rádios largos, com a pesquisa em baixo e a velocidade ao lado. */
  private String medida(boolean pontes) {
    return "(function(){var q='width=" + largura + ",viewport-fit=cover,user-scalable=no',f=function(){var m=document.querySelector('meta[name=viewport]');if(m&&m.content!=q)m.content=q;return m};"
        + "if(!f()&&window.MutationObserver){var o=new MutationObserver(function(){if(f())o.disconnect()});o.observe(document,{childList:true,subtree:true})}})();" + (pontes ? PONTE : "");
  }
  private int largura = 721;

  private final Activity c;
  private final FrameLayout caixa;
  private WebView pagina;
  TextToSpeech voz;
  volatile boolean vozPronta;
  volatile String porDizer;
  volatile int nrFrase;
  final AudioManager.OnAudioFocusChangeListener foco = f -> { };
  final android.os.Handler relogio = new android.os.Handler(android.os.Looper.getMainLooper());
  final Runnable largar = () -> baixarMusica(false);

  Mapa(Activity a, FrameLayout f) { c = a; caixa = f; }

  /** Põe o mapa neste retângulo (em pontos do ecrã). Escondido continua ligado, para a viagem não parar. */
  void mostrar(int x, int y, int l, int a) {
    int nova = a > 0 ? Math.max(660, Math.round(418f * l / a)) : largura; boolean mudou = nova != largura; largura = nova;
    if (pagina == null) criar(); else if (mudou) pagina.evaluateJavascript(medida(false), null);
    if (pagina == null) return;
    FrameLayout.LayoutParams p = new FrameLayout.LayoutParams(l, a); p.leftMargin = x; p.topMargin = y;
    // cantos redondos, na mesma proporção da moldura (56 em 672)
    float raio = a * 56f / 672;
    pagina.setOutlineProvider(new android.view.ViewOutlineProvider() { @Override public void getOutline(View v, android.graphics.Outline o) { o.setRoundRect(0, 0, v.getWidth(), v.getHeight(), raio); } });
    pagina.setClipToOutline(true);
    pagina.setLayoutParams(p); pagina.setVisibility(View.VISIBLE);
  }
  void esconder() { if (pagina != null) pagina.setVisibility(View.INVISIBLE); }
  boolean aberto() { return pagina != null; }
  /** Fecha de vez: outro estilo não gasta memória nem dados com o mapa. */
  void fechar() {
    baixarMusica(false); vozPronta = false;
    if (voz != null) voz.shutdown(); voz = null;
    if (pagina != null) { caixa.removeView(pagina); pagina.destroy(); } pagina = null;
  }

  /** Escreve a morada na pesquisa do Norteo. Insiste durante um minuto, porque a página pode ainda estar a abrir. */
  private String procura = "";
  private int vezes;
  private final Runnable escrever = this::escrever;
  void procurar(String q) { procura = q; vezes = 0; if (pagina == null) criar(); escrever(); }
  private void escrever() {
    relogio.removeCallbacks(escrever);
    if (pagina == null || procura.isEmpty()) return;
    if (++vezes > 60) { procura = ""; return; }
    pagina.evaluateJavascript("(function(t){var q=document.getElementById('q');if(!q||!q.oninput)return false;q.value=t;if(q.onfocus)q.onfocus();q.focus();q.oninput();return true})(" + org.json.JSONObject.quote(procura) + ")",
        r -> { if ("true".equals(r)) procura = ""; else relogio.postDelayed(escrever, 1000); });
  }

  private void criar() {
    voz = new TextToSpeech(c.getApplicationContext(), e -> { if (e == TextToSpeech.SUCCESS && voz != null) prepararVoz(); });
    pagina = new WebView(c);
    pagina.setBackgroundColor(0xFF1B1C20);
    WebSettings s = pagina.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setGeolocationEnabled(true);
    s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setTextZoom(100); s.setUseWideViewPort(true); s.setLoadWithOverviewMode(true);
    pagina.addJavascriptInterface(new Voz(), "AndroidVoz");
    pagina.setWebChromeClient(new WebChromeClient() {
      @Override public void onGeolocationPermissionsShowPrompt(String o, GeolocationPermissions.Callback k) {
        k.invoke(o, SITIO.equals(Uri.parse(o).getHost()) && c.checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED, false);
      }
    });
    pagina.setWebViewClient(new WebViewClient() {
      @Override public void onPageStarted(WebView v, String u, android.graphics.Bitmap i) { v.evaluateJavascript(medida(true), null); }
      @Override public void onPageFinished(WebView v, String u) { v.evaluateJavascript(medida(true), null); }
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return abrirFora(r.getUrl().toString()); }
      @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
        if (r.isForMainFrame()) aviso("Sem ligação à internet", "Liga o rádio à internet e tenta outra vez.");
      }
      // se o mapa rebentar por falta de memória, o resto do ecrã continua
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) { fechar(); return true; }
    });
    caixa.addView(pagina, Math.min(1, caixa.getChildCount())); // por cima do ecrã e por baixo do símbolo de arranque
    Matcher m = Pattern.compile("Chrome/(\\d+)").matcher(s.getUserAgentString());
    int versao = m.find() ? Integer.parseInt(m.group(1)) : 0;
    if (versao > 0 && versao < MINIMO)
      aviso("É preciso atualizar", "O motor da internet deste rádio está na versão " + versao + " e o mapa precisa da " + MINIMO + ". Atualiza o \"Android System WebView\" e o Chrome na Play Store.");
    else pagina.loadUrl(endereco);
  }
  private void aviso(String titulo, String texto) {
    pagina.loadDataWithBaseURL(null, "<meta name=viewport content='width=device-width'><body style='font:20px sans-serif;background:#1b1c20;color:#f1f1f4;padding:8vh 8vw'><h1 style='font-size:28px'>"
        + titulo + "</h1><p>" + texto + "</p><p><a style='color:#ff7a80;font-size:24px' href='" + endereco + "'>Tentar outra vez</a></p>", "text/html", "utf-8", null);
  }

  /** Sítios que têm de abrir na app instalada, nunca na página deles. */
  static String app(String sitio) {
    if ("waze.com".equals(sitio)) return "com.waze";
    if ("www.google.com".equals(sitio)) return "com.google.android.apps.maps";
    if ("open.spotify.com".equals(sitio)) return "com.spotify.music";
    if ("music.apple.com".equals(sitio)) return "com.apple.android.music";
    if ("music.youtube.com".equals(sitio)) return "com.google.android.apps.youtube.music";
    return null;
  }

  /** O GPS abre aqui dentro; Waze, Google Maps e música abrem na sua app; o resto no browser. */
  boolean abrirFora(String u) {
    Uri x = Uri.parse(u);
    if ("https".equals(x.getScheme()) && SITIO.equals(x.getHost())) return false;
    if ("https".equals(x.getScheme())) {
      String app = app(x.getHost());
      try { c.startActivity(new Intent(Intent.ACTION_VIEW, x).addCategory(Intent.CATEGORY_BROWSABLE).setPackage(app)); }
      catch (RuntimeException e) { Toast.makeText(c, app == null ? "Não há nenhuma app para abrir isto." : "Essa app não está instalada neste aparelho.", Toast.LENGTH_LONG).show(); }
    }
    return true;
  }

  /* Pede ao Android para baixar a música das outras apps enquanto se fala, e devolve-lhe o som no fim */
  @SuppressWarnings("deprecation") // funciona em todos os Androids a partir do 5
  void baixarMusica(boolean sim) {
    AudioManager a = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE);
    if (a == null) return;
    relogio.removeCallbacks(largar);
    if (sim) {
      a.requestAudioFocus(foco, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_MAY_DUCK);
      relogio.postDelayed(largar, 20000); // se o fim da frase nunca chegar, a música não fica baixa
    } else a.abandonAudioFocus(foco);
  }
  @SuppressWarnings("deprecation")
  void falarJa(String t) {
    String n = "f" + (++nrFrase);
    baixarMusica(true);
    if (voz.speak(t, TextToSpeech.QUEUE_FLUSH, null, n) != TextToSpeech.SUCCESS) baixarMusica(false);
  }
  void acabou(String n) { if (("f" + nrFrase).equals(n)) baixarMusica(false); } // a frase cortada por outra não conta

  void prepararVoz() {
    voz.setOnUtteranceProgressListener(new android.speech.tts.UtteranceProgressListener() {
      @Override public void onStart(String n) { }
      @Override public void onDone(String n) { acabou(n); }
      @Override public void onError(String n) { acabou(n); }
    });
    int r = voz.setLanguage(new Locale("pt", "PT"));
    if (r < 0) r = voz.setLanguage(new Locale("pt"));
    if (r < 0) { Toast.makeText(c, "Falta a voz em português: Definições, Conversão de texto em voz.", Toast.LENGTH_LONG).show(); return; }
    vozPronta = true;
    String t = porDizer; porDizer = null;
    if (t != null) falarJa(t);
  }
  class Voz {
    /* as vozes em português que funcionam sem internet: [{name, lang}] */
    @JavascriptInterface public String vozes() {
      org.json.JSONArray l = new org.json.JSONArray();
      if (vozPronta) try {
        java.util.TreeMap<String, String> m = new java.util.TreeMap<String, String>();
        for (android.speech.tts.Voice v : voz.getVoices())
          if (("pt".equals(v.getLocale().getLanguage()) || "por".equals(v.getLocale().getLanguage())) && !v.isNetworkConnectionRequired() && !v.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))
            m.put(v.getName(), v.getLocale().getCountry().startsWith("BR") ? "pt-BR" : "pt-PT");
        for (java.util.Map.Entry<String, String> e : m.entrySet()) l.put(new org.json.JSONObject().put("name", e.getKey()).put("lang", e.getValue()));
      } catch (Exception e) { return "[]"; } // há motores de voz que não sabem dizer as vozes que têm
      return l.toString();
    }
    @JavascriptInterface public void falar(String t, String nome, float ritmo) {
      if (vozPronta) try {
        voz.setSpeechRate(Math.max(.5f, Math.min(2f, ritmo)));
        if (nome.length() > 0 && (voz.getVoice() == null || !nome.equals(voz.getVoice().getName())))
          for (android.speech.tts.Voice v : voz.getVoices()) if (nome.equals(v.getName())) { voz.setVoice(v); break; }
      } catch (Exception e) { /* fala com a voz que estiver */ }
      dizer(t);
    }
    @JavascriptInterface public void dizer(String t) { if (vozPronta) falarJa(t); else porDizer = t; }
    @JavascriptInterface public void calar() { porDizer = null; if (vozPronta) voz.stop(); baixarMusica(false); }
    /* para as vozes gravadas, que tocam na página */
    @JavascriptInterface public void baixar(boolean sim) { baixarMusica(sim); }
  }

}
