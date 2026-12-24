package pt.carro.inicio;

import android.content.Context;
import android.content.SharedPreferences;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageInfo;
import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Enumeration;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

/**
 * Volume próprio do rádio, fora dos canais do Android. Em rádios alps/ZQ há propriedades como persist.car.af_master_volume (0 a 1).
 * Aqui só se lê: nada muda no rádio.
 */
class VolumeCarro {
    private static final String[] CERTAS = {"persist.car.af_master_volume", "car.af_master_volume"};
    private static volatile Set<String> nomes = new HashSet<>(java.util.Arrays.asList(CERTAS));
    private static java.lang.reflect.Method get;
    private final Map<String, String> antes = new HashMap<>();

    static String ler(String k) {
        try {
            if (get == null) get = Class.forName("android.os.SystemProperties").getMethod("get", String.class);
            return (String) get.invoke(null, k);
        } catch (Exception e) { return ""; }
    }
    /** Procura uma vez as propriedades de volume que este rádio tem. Fora do fio principal. */
    static void procurar() {
        Set<String> s = new HashSet<>(java.util.Arrays.asList(CERTAS));
        try {
            java.lang.Process p = new ProcessBuilder("getprop").redirectErrorStream(true).start();
            try (BufferedReader r = new BufferedReader(new InputStreamReader(p.getInputStream()))) {
                for (String l; (l = r.readLine()) != null; ) {
                    int k = l.indexOf("]: ["); if (k < 1) continue;
                    String n = l.substring(1, k), m = n.toLowerCase(java.util.Locale.ROOT);
                    if (m.contains("vol") && !m.startsWith("ro.") && !m.contains("def") && (m.contains("car") || m.contains("mcu")) && l.substring(k + 4).matches("[0-9.]{1,8}\\]")) s.add(n);
                }
            }
        } catch (Exception ignored) { }
        nomes = s;
    }
    static String resumo() {
        StringBuilder s = new StringBuilder();
        for (String k : new TreeSet<>(nomes)) { String v = ler(k); if (!v.isEmpty()) s.append(' ').append(k).append('=').append(v); }
        return s.length() == 0 ? " nenhum" : s.toString();
    }
    void esquecer() { antes.clear(); }
    /** {valor, máximo} se algum mudou desde a última vez, ou null. */
    int[] mudou() {
        int[] r = null;
        for (String k : nomes) {
            String v = ler(k), o = antes.put(k, v);
            if (o == null || o.isEmpty() || v.isEmpty() || v.equals(o)) continue;
            try {
                float f = Float.parseFloat(v);
                if (f < 0 || f > 100) continue;
                // com vírgula é uma fração; os outros são degraus, quase sempre de 0 a 40
                r = v.contains(".") && f <= 1 ? new int[]{Math.round(f * 100), 100} : new int[]{Math.round(f), f > 40 ? 100 : 40};
            } catch (NumberFormatException ignored) { }
        }
        return r;
    }

    // ---- nomes dos avisos de volume, tirados das apps que vieram com o rádio
    private static final Pattern AVISO = Pattern.compile("(?:android|com|car)\\.[A-Za-z0-9_.]*(?:vol|VOL|Vol)[A-Za-z0-9_.]*");
    /** Uma vez por versão do rádio; o resultado fica guardado. Fora do fio principal. */
    static Set<String> avisos(Context c) {
        SharedPreferences p = c.getSharedPreferences("carro", Context.MODE_PRIVATE);
        if (android.os.Build.FINGERPRINT.equals(p.getString("de", ""))) return p.getStringSet("avisos", new HashSet<>());
        Set<String> s = new TreeSet<>();
        for (PackageInfo i : c.getPackageManager().getInstalledPackages(0)) {
            ApplicationInfo a = i.applicationInfo;
            if (!i.packageName.startsWith("android.car.") || a == null || (a.flags & ApplicationInfo.FLAG_SYSTEM) == 0) continue;
            try (ZipFile z = new ZipFile(a.sourceDir)) {
                for (Enumeration<? extends ZipEntry> e = z.entries(); e.hasMoreElements(); ) {
                    ZipEntry x = e.nextElement();
                    if (x.getName().matches("classes\\d*\\.dex")) try (InputStream d = z.getInputStream(x)) { ler(d, s); }
                }
            } catch (Exception ignored) { }
        }
        Set<String> r = new HashSet<>();
        for (String x : s) if (r.size() < 40) r.add(x);
        p.edit().putString("de", android.os.Build.FINGERPRINT).putStringSet("avisos", r).apply();
        return r;
    }
    private static void ler(InputStream d, Set<String> s) throws java.io.IOException {
        byte[] b = new byte[65536 + 200]; int resto = 0;
        for (int n; (n = d.read(b, resto, 65536)) > 0; ) {
            int t = resto + n;
            Matcher m = AVISO.matcher(new String(b, 0, t, StandardCharsets.ISO_8859_1));
            // o que toca no fim do pedaço pode estar cortado: apanha-se inteiro no seguinte
            while (m.find()) if (m.end() < t && m.end() - m.start() < 120 && !(resto > 0 && m.start() == 0) && !m.group().startsWith("android.media.")) s.add(m.group());
            resto = Math.min(200, t); System.arraycopy(b, t - resto, b, 0, resto);
        }
    }
}
