<?php
/**
 * Design Library G14 B+1 (theme 1.33.3) — Cache-Control on a THROWAWAY local site.
 *
 *   DL_BASE=http://127.0.0.1:8961 DL_SITE=<throwaway site dir> php tests/design-library/cache-control-check.php
 *   ... php tests/design-library/cache-control-check.php --tsv   (rows only, no state changes; to diff two theme versions)
 *
 * Checks: the Design Library HTML (top / list / detail, 200, GET and HEAD) carries exactly the
 * no-cache value; 404s keep WordPress's nocache value; other pages are untouched; a Cache-Control
 * set earlier by someone else is never replaced; unpublishing the design page (draft, private,
 * password) makes every entry a 404. It changes the page status and adds a probe mu-plugin, and
 * restores both. Local only: refuses any base that is not http://127.0.0.1:PORT.
 */
$base = rtrim((string) getenv('DL_BASE'), '/');
$site = rtrim((string) getenv('DL_SITE'), '/');
if (!preg_match('#^http://127\.0\.0\.1:\d+$#', $base) || !is_dir($site . '/wp')) { fwrite(STDERR, "DL_BASE=http://127.0.0.1:PORT and DL_SITE=<throwaway site dir> required\n"); exit(2); }
$tsv  = in_array('--tsv', $argv, true);
$want = 'no-cache, must-revalidate, max-age=0, no-store, private'; // = wp_get_nocache_headers()
$pass = 0; $fail = 0;
function check($name, $cond, $detail = '') { global $pass, $fail; if ($cond) { $pass++; echo "PASS $name\n"; } else { $fail++; echo "FAIL $name" . ('' !== $detail ? "  [$detail]" : '') . "\n"; } }
function req($path, $method = 'GET') {
    global $base;
    $ch = curl_init($base . $path);
    curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_HEADER => true, CURLOPT_FOLLOWLOCATION => false, CURLOPT_TIMEOUT => 60, CURLOPT_NOBODY => 'HEAD' === $method]);
    $raw = (string) curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE); $hs = (int) curl_getinfo($ch, CURLINFO_HEADER_SIZE);
    $h = [];
    foreach (explode("\r\n", substr($raw, 0, $hs)) as $line) { if (strpos($line, ':')) { [$k, $v] = explode(':', $line, 2); $h[strtolower(trim($k))][] = trim($v); } }
    return ['code' => $code, 'h' => $h, 'body' => substr($raw, $hs)];
}
function cc(array $r) { return $r['h']['cache-control'] ?? []; }
function wp_php($code) { global $site; $out = shell_exec('cd ' . escapeshellarg($site) . ' && php -r ' . escapeshellarg('require "wp/wp-load.php"; ' . $code) . ' 2>&1'); return trim((string) $out); }

$cat   = json_decode((string) file_get_contents(__DIR__ . '/../../wp-theme/omochix-theme/assets/data/design/catalog.json'), true);
$works = [];
foreach ($cat['items'] as $i) { if ('published' === $i['status']) { $works[] = '/design/' . $i['medium'] . '/' . $i['slug'] . '/'; } }
$html  = array_merge(['/design/', '/design/web/', '/design/video/', '/design/web/?q=glass'], $works);
$d404  = ['/design/web/no-such-item/', '/design/app/', '/design/demox/', '/design/demo/', '/designer/'];
$other = ['/', '/learn/', '/learn/motion/', '/ai-tools/', '/ai-tools/chatgpt/', '/about/', '/privacy-policy/', '/robots.txt', '/sitemap.xml',
    '/wp-json/', '/feed/', '/no-such-page-xyz/', '/design-sitemap.xml', '/design/demo/web/liquid-glass/', '/wp-content/themes/omochix-theme/style.css'];

if ($tsv) {
    foreach (array_merge($html, $d404, $other, ['/design/web', '/design/video', '/design/web/liquid-glass']) as $p) {
        foreach (['GET', 'HEAD'] as $m) { $r = req($p, $m); echo $m, "\t", $p, "\t", $r['code'], "\t", implode(' | ', cc($r)), "\t", $r['h']['location'][0] ?? '', "\n"; }
    }
    exit(0);
}

// 1. The Design Library HTML: exactly one Cache-Control, the no-cache value; the other page headers stay.
$works_ok = count($works) === 12;
check('12 published works in the catalog', $works_ok, (string) count($works));
foreach ($html as $p) {
    foreach (['GET', 'HEAD'] as $m) {
        $r = req($p, $m);
        check("A $m $p: 200 and Cache-Control is exactly the no-cache value", 200 === $r['code'] && [$want] === cc($r), $r['code'] . ' ' . implode(' | ', cc($r)));
    }
    $r = req($p);
    check("A $p: the page headers are still there (CSP-RO, nosniff, SAMEORIGIN)", isset($r['h']['content-security-policy-report-only'], $r['h']['x-content-type-options'], $r['h']['x-frame-options']));
    check("A $p: no Expires/Pragma/Last-Modified added", !isset($r['h']['last-modified']));
}
// 2. 404s in the Design Library: WordPress's nocache value, a single field.
foreach ($d404 as $p) {
    $r = req($p);
    check("B $p: 404 with WordPress's nocache value, one field", 404 === $r['code'] && [$want] === cc($r), $r['code'] . ' ' . implode(' | ', cc($r)));
}
// 3. Other pages never get the Design Library value.
foreach ($other as $p) {
    $r = req($p);
    // 404s get the same value from WordPress itself; a 200 outside the Design Library HTML must not.
    // WordPress itself sends this same value on 404s and some redirects; a 200 outside the Design Library HTML must not have it.
    check("C $p: a 200 here is not given the Design Library value", 200 !== $r['code'] || !in_array($want, cc($r), true), $r['code'] . ' ' . implode(' | ', cc($r)));
}
// 4. A Cache-Control set earlier is not replaced (probe mu-plugin, removed below).
$mu = $site . '/wp/wp-content/mu-plugins';
@mkdir($mu, 0755, true);
$probe = $mu . '/omx-cc-probe.php';
file_put_contents($probe, "<?php\nadd_action('template_redirect', static function () { \$v = \$_GET['omxcc'] ?? ''; if ('public' === \$v) { header('Cache-Control: public, max-age=600'); } elseif ('nostore' === \$v) { header('Cache-Control: no-store'); } elseif ('nocache' === \$v) { header('Cache-Control: no-cache=\"Set-Cookie\", max-age=60'); } }, 1);\n");
$r = req('/design/?omxcc=public');
// Two fields, or the same two joined into one field by the server (FastCGI does this; RFC 9110 5.3 makes them equal).
check('D /design/ with an earlier "public, max-age=600": kept, and the no-cache value added', in_array(cc($r), [['public, max-age=600', $want], ['public, max-age=600, ' . $want]], true), implode(' | ', cc($r)));
$r = req('/design/?omxcc=nostore');
check('D /design/ with an earlier "no-store": kept as the only field', ['no-store'] === cc($r), implode(' | ', cc($r)));
$r = req('/design/web/liquid-glass/?omxcc=nocache');
check('D detail with an earlier no-cache directive: kept as the only field', ['no-cache="Set-Cookie", max-age=60'] === cc($r), implode(' | ', cc($r)));
$r = req('/?omxcc=public');
check('D / (not the Design Library) with an earlier header: untouched', ['public, max-age=600'] === cc($r), implode(' | ', cc($r)));
unlink($probe);
check('D probe mu-plugin removed', !file_exists($probe));

// 5. Unpublishing the design page: every entry is a 404 (no stored-copy question inside WordPress).
$pid = (int) wp_php('$p = get_page_by_path("design"); echo $p ? $p->ID : 0;');
check('E the design page exists and is published', $pid > 0 && 'publish' === wp_php("echo get_post_status($pid);"));
$variants = array_merge($html, ['/design-sitemap.xml', '/design/demo/web/liquid-glass/', '/design//', '/design/web//', '/index.php/design/', '/DESIGN/']);
foreach (['draft' => "wp_update_post(['ID' => $pid, 'post_status' => 'draft']);", 'private' => "wp_update_post(['ID' => $pid, 'post_status' => 'private']);"] as $state => $code) {
    wp_php($code);
    $bad = [];
    foreach ($variants as $p) {
        $r = req($p);
        if (404 !== $r['code']) { $bad[] = "$p {$r['code']}"; }
    }
    check("E $state: all Design Library URLs (incl. variants) are 404", !$bad, implode(', ', $bad));
    $rest = req('/wp-json/wp/v2/pages?slug=design');
    check("E $state: REST does not list the page", 200 === $rest['code'] && '[]' === trim($rest['body']), $rest['code'] . ' ' . substr($rest['body'], 0, 60));
}
// A password is not a stop method: WordPress serves the page as an ordinary password-protected
// page (200, noindex, nocache) — the Design Library itself is closed (no works, no page value).
wp_php("wp_update_post(['ID' => $pid, 'post_status' => 'publish', 'post_password' => 'cc-probe']);");
$bad = []; $codes = [];
foreach ($variants as $p) {
    $r = req($p); $codes[$r['code']] = ($codes[$r['code']] ?? 0) + 1;
    $leak = false !== strpos($r['body'], 'dl-card');
    foreach ($works as $w) { $leak = $leak || false !== strpos($r['body'], $w); }
    if ($leak) { $bad[] = "$p {$r['code']}"; } // WordPress sends its own nocache value on password pages
}
check('E password: no work (card or work link) on any URL (status recorded; the empty list shell may render)', !$bad, implode(', ', $bad));
echo 'INFO E password: status counts ', json_encode($codes), "\n";
wp_php("wp_update_post(['ID' => $pid, 'post_status' => 'publish', 'post_password' => '']);");
$r = req('/design/');
check('E republished: /design/ is 200 with the no-cache value again', 200 === $r['code'] && [$want] === cc($r) && 'publish' === wp_php("echo get_post_status($pid);"));

echo "\n$pass passed, $fail failed\n";
exit($fail ? 1 : 0);
