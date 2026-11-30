#!/usr/bin/env python3
"""Theme 1.33.3 release kit generator (A-7): from the OFFICIAL bundle of the release commit, generate the K-aware deploy, the read-only
audit G1-1333, the K-aware rollback G2-1333 and the post-apply checks. Never connects anywhere; refuses to overwrite.

  python3 -I tools/release/ops/gen-kit-1333.py --bundle DIR --plan-sha256 SHA --rel1332 DIR --r3 DIR --out NEW_DIR

  --bundle       the output of `build.py --commit C --out DIR` and `plan.py --commit C --out DIR` for the release commit C,
                 plus tools/release/deploy.py of C copied in as deploy.py
  --plan-sha256  the SHA-256 of release-plan.json recorded when the release is approved (never read from a file)
  --rel1332      the 1.33.2 release folder (its bundle and operator scripts are the reviewed sources reused here)
  --r3           the K dry-run r3 folder (reviewed G1 rev3, audit copy k5, K-aware rollback k5, publish-gate check)
  --out          a NEW folder for the kit (must not exist)

Derived from the reviewed gen5 generator (gen-1333.py e6bc5a25...): only this input section differs (the official bundle replaces
the candidate the earlier generator built from a working tree). Every input is pinned: the reviewed sources by SHA-256, the bundle by
the recorded plan SHA-256 and by the reviewed 1.33.3 theme content (manifest 797fa5cf..., 294 files, 3 files changed against 1.33.2).
"""
import argparse, hashlib, io, json, os, re, stat, sys, zipfile

ap = argparse.ArgumentParser()
for n in ('--bundle', '--plan-sha256', '--rel1332', '--r3', '--out'):
    ap.add_argument(n, required=True)
A = ap.parse_args()
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, 'rb').read()
if not re.fullmatch(r'[0-9a-f]{64}', A.plan_sha256):
    sys.exit('STOP: --plan-sha256 must be 64 hex characters')
K = os.path.abspath(A.out)
if os.path.lexists(K):
    sys.exit('STOP: %s exists' % K)
B2 = os.path.join(A.rel1332, 'bundle')
R3 = A.r3
BD = A.bundle

def pin(path, want):
    d = rd(path)
    if sha(d) != want:
        sys.exit('STOP: %s is not the reviewed file (sha256 %s)' % (path, sha(d)))
    return d

PLAN2 = pin(os.path.join(B2, 'release-plan.json'), '4555c8558e0be98515577bfe01fc0152f908529e15b88413a55e8c44cfd29a30')
MAN2 = pin(os.path.join(B2, 'omochix-theme-1.33.2.manifest.sha256'), '3a1b2f77fffb01c460fbc590d03b5ee52681aff63790fb5b18e882071ada9da5')
DREM2 = pin(os.path.join(B2, 'ops', 'prod-deploy-remote-1332.sh'), '0e271b0cdf40129eb7e89008f0660de7520df0bd436217adffcf1dcbfaabb15d').decode()
RB5 = pin(os.path.join(R3, 'g2', 'prod-rollback-remote-1332k5.sh'), '3a07749fa5e1176dc120d131844f736cb40aa0ef467c5fe676d2b9bba981160e').decode()
KAUD = pin(os.path.join(R3, 'operator-g1', 'run-kaudit.sh'), 'bba66a38049a79301b5c5b0e3220b2aa96b07bfa1f60e3d7b3b526cab9b85fdf').decode()
AUD5 = pin(os.path.join(R3, 'g1', 'prod-readonly-audit-1332k5.sh'), '72178e2aeb82cec0e5ea6ddcb5d67fb17309083339d1cde9d131be83ecd56c27')
GATE = pin(os.path.join(R3, 'g2', 'design-gate-404-check.py'), '8e98580e95c76af2ca46f7de90fe466ef3c1132b9dd57df117f2a2537e18b2cc')
HC2 = pin(os.path.join(A.rel1332, 'operator', 'http-check-1332.py'), 'e96b977cb31adf9de33fcd7a3b62439d25a62f4e2610899b8fc9b6b9194a31d6').decode()
QA_JS = pin(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'postapply-browser-qa-1333.js'), '83333d307ce790b46447aa5140f12e57e28fc48b8020ba90c6f98ac1985718c6')
plan2 = json.loads(PLAN2)

# ------------------------------------------------------------------ the official bundle of the release commit
ZNAME, MNAME, RNAME, CNAME = 'omochix-theme-1.33.3.zip', 'omochix-theme-1.33.3.manifest.sha256', 'omochix-theme-1.33.3.rollback.manifest.sha256', 'omochix-theme-1.33.3.changes.txt'
def bfile(n):
    p = os.path.join(BD, n)
    if os.path.islink(p) or not os.path.isfile(p):
        sys.exit('STOP: the bundle has no regular file %s' % n)
    return rd(p)
PLAN = bfile('release-plan.json')
if sha(PLAN) != A.plan_sha256:
    sys.exit('STOP: release-plan.json is not the recorded plan (%s)' % sha(PLAN))
if bfile('release-plan.json.sha256').split()[:1] != [A.plan_sha256.encode()]:
    sys.exit('STOP: release-plan.json.sha256 does not name the recorded plan')
plan = json.loads(PLAN)
if not re.fullmatch(r'[0-9a-f]{40}', str(plan.get('commit', ''))):
    sys.exit('STOP: the plan is not made from a release commit')
if sorted(plan.get('packages', {})) != ['theme']:
    sys.exit('STOP: the plan is not theme only')
P3 = plan['packages']['theme']
if (P3.get('name'), P3.get('version'), P3.get('from'), P3.get('target'), P3.get('manifest'), P3.get('zip')) != ('omochix-theme', '1.33.3', '1.33.2', 'themes/omochix-theme', MNAME, ZNAME):
    sys.exit('STOP: the plan package is not omochix-theme 1.33.2 -> 1.33.3')
MAN3 = bfile(MNAME)
if sha(MAN3) != P3['manifest_sha256'] or sha(MAN3) != '797fa5cf74805c63ad7a623d1e456933c7de146538bcab0dd39674527e099996':
    sys.exit('STOP: the 1.33.3 manifest is not the reviewed content (797fa5cf...): %s' % sha(MAN3))
ZIP = bfile(ZNAME)
if sha(ZIP) != P3['zip_sha256'] or bfile(ZNAME + '.sha256').split()[:1] != [sha(ZIP).encode()]:
    sys.exit('STOP: the zip does not match the plan or its .sha256')
man2 = {l[66:]: l[:64] for l in MAN2.decode().splitlines() if l}
man3 = {l[66:]: l[:64] for l in MAN3.decode().splitlines() if l}
with zipfile.ZipFile(io.BytesIO(ZIP)) as z:
    zf = {i.filename[len('omochix-theme/'):]: sha(z.read(i)) for i in z.infolist() if not i.filename.endswith('/')}
if zf != man3 or len(man3) != 294:
    sys.exit('STOP: the zip and the manifest differ, or not 294 files')
CHANGED = ['assets/data/design/catalog.json', 'inc/design-library.php', 'style.css']
if sorted(set(man2) ^ set(man3)) != [] or sorted(k for k in man3 if man3[k] != man2[k]) != sorted(CHANGED):
    sys.exit('STOP: 1.33.3 is not exactly the 3 reviewed files changed against 1.33.2')
want_steps = [(i + 1, 'theme', p, 'themes/omochix-theme/' + p, 'replace', man2[p], man3[p]) for i, p in enumerate(CHANGED)]
have_steps = [(s.get('n'), s.get('package'), s.get('path'), s.get('target'), s.get('action'), s.get('old_sha256'), s.get('new_sha256')) for s in plan.get('steps', [])]
if have_steps != want_steps:
    sys.exit('STOP: the plan steps are not the reviewed 3 replace steps (catalog.json, inc/design-library.php, style.css last)')
if plan.get('rollback_order') != [['theme', 'style.css'], ['theme', 'inc/design-library.php'], ['theme', 'assets/data/design/catalog.json']]:
    sys.exit('STOP: the plan rollback order is not the reviewed one')
DEPLOY = bfile('deploy.py')
if sha(DEPLOY) != '718fe434b9b3867c2b776e2b47311a6be95f20e038c72f07a3e09387442b4586':
    sys.exit('STOP: deploy.py is not the reviewed tool (718fe434...)')
ROLLMAN = bfile(RNAME)
if {l[66:]: l[:64] for l in ROLLMAN.decode().splitlines() if l} != {p: man2[p] for p in CHANGED}:
    sys.exit('STOP: the rollback manifest is not the 3 files with their 1.33.2 SHA-256')
CHANGES = bfile(CNAME)
LABEL = ('release commit %s' % plan['commit'][:7]).encode()

def put(rel, data, mode=0o644, label=True):
    p = os.path.join(K, rel)
    if os.path.exists(p):
        sys.exit('STOP: %s exists' % p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if isinstance(data, str):
        data = data.encode()
    if label:   # only the generated text files carry the label; the copied bundle files are written byte for byte (review A2 A-1)
        data = data.replace(b'@LABEL@', LABEL)
    with open(p, 'xb') as fh:
        fh.write(data)
    os.chmod(p, mode)
    print('%s  %s' % (sha(data), rel))
    return sha(data)

PSHA, ZSHA, MSHA = A.plan_sha256, sha(ZIP), sha(MAN3)
bundle = {'deploy.py': DEPLOY, CNAME: CHANGES, MNAME: MAN3, RNAME: ROLLMAN, ZNAME: ZIP, ZNAME + '.sha256': bfile(ZNAME + '.sha256'),
          'release-plan.json': PLAN, 'release-plan.json.sha256': bfile('release-plan.json.sha256')}
for n, b in bundle.items():
    put('bundle/' + n, b, label=False)
SUMS = ''.join('%s  %s\n' % (sha(b), n) for n, b in sorted(bundle.items())).encode()
SUMS_SHA = put('bundle/SHA256SUMS', SUMS, label=False)
BUNDLE_LIST = sorted(bundle)
put('operator/postapply-browser-qa-1333.js', QA_JS, label=False)

# ------------------------------------------------------------------ reused reviewed blocks
CORE_BLOCK = DREM2[DREM2.index("CORE_EXPECTED='"):DREM2.index("DP() {")]
HT_BLOCK = RB5[RB5.index("HT_CHECK_PY='"):RB5.index('ht_state() {')]
PY_BLOCK = DREM2[DREM2.index('PY=""'):DREM2.index('echo "== 1. bundle')]
assert 'core_check()' in CORE_BLOCK and 'kb=base64' in HT_BLOCK

OLD2 = {s['target']: s['old_sha256'] for s in plan2['steps'] if s['action'] == 'replace'}
STAGE2 = 'omochix-release-1.33.2-6783826'
STAGE3 = 'omochix-release-1.33.3-' + plan['commit'][:7]

COMMON_HEAD = '''set -u
umask 077
EXPECT_PLAN=@PSHA@
EXPECT_DEPLOY=718fe434b9b3867c2b776e2b47311a6be95f20e038c72f07a3e09387442b4586
QA=(); [ -n "${OMX_QA:-}" ] && QA=(--qa "$OMX_QA")       # local tests only; never set in production
m() { sed -e "s#$HOME#~#g"; }
stop() { echo "STOP: $*"; echo "RESULT STOPPED"; exit 2; }
echo "== 0. context: $(date -u +%FT%TZ) staging=$(pwd | m) mode=$([ ${#QA[@]} -gt 0 ] && echo QA-COPY || echo PRODUCTION)"
@PY_BLOCK@
echo "== 1. bundle (SHA256SUMS, plan, deploy.py)"
"$PY" -I -c '
import hashlib, sys
want = @WANT_LIST@
rows = [l.split(None, 1) for l in open("SHA256SUMS") if l.strip()]
names = [r[1].strip() for r in rows]
if sorted(names) != sorted(want): print("SHA256SUMS does not list exactly the 8 release files"); sys.exit(1)
bad = [n for h, n in ((r[0], r[1].strip()) for r in rows) if hashlib.sha256(open(n, "rb").read()).hexdigest() != h]
print("SHA256SUMS: %d/%d OK" % (len(rows) - len(bad), len(rows)))
sys.exit(1 if bad else 0)' </dev/null || stop "the bundle does not match SHA256SUMS"
sha() { "$PY" -I -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1" </dev/null; }
[ "$(sha release-plan.json)" = "$EXPECT_PLAN" ] || stop "release-plan.json is not the approved plan"
[ "$(cut -c1-64 release-plan.json.sha256)" = "$EXPECT_PLAN" ] || stop "release-plan.json.sha256 does not name the approved plan"
[ "$(sha deploy.py)" = "$EXPECT_DEPLOY" ] || stop "deploy.py is not the verified tool"
echo "plan $EXPECT_PLAN and deploy.py $EXPECT_DEPLOY: OK"
P=(--plan release-plan.json --plan-sha256 "$EXPECT_PLAN"); V=(--expect-wp 7.1.5)
@CORE_BLOCK@DP() { "$PY" -I deploy.py "$@" ${QA[@]+"${QA[@]}"} </dev/null 2>&1; }
WEB="${OMX_QA:-$HOME/web}"
CORE_DIR="$WEB/wp-content/plugins/omochix-core"
THEME_DIR="$WEB/wp-content/themes/omochix-theme"
HT="$WEB/.htaccess"; HT_WANT="${OMX_HT_WANT_QA:-bfa6318044b7af55cde62c14d16f43879b6d6110e762a050a1e41f07d6de5c65}"
[ -n "${OMX_HT_WANT_QA:-}" ] && [ -z "${OMX_QA:-}" ] && stop "OMX_HT_WANT_QA is for throwaway-copy tests only"
@HT_BLOCK@ht_state() { "$PY" -I -c "$HT_CHECK_PY" "$HT" "$HT_WANT" </dev/null; }
HT_BEFORE=""
k_idle() {   # the K flag is absent, no K tool lock, no K tool temp file (the deploy/rollback never touches any of them)
  [ ! -e "$WEB/.omx-design-demo-off" ] && [ ! -L "$WEB/.omx-design-demo-off" ] || { echo "K flag present: $([ -L "$WEB/.omx-design-demo-off" ] && echo symlink || echo file)"; return 1; }
  [ ! -e "$(dirname "$WEB")/.omochix-k-tool.lock" ] || { echo "K tool lock present"; return 1; }
  [ "$(ls -a "$WEB" 2>/dev/null | grep -c '^\\.omochix-k-tmp-')" = 0 ] || { echo "K tool temp file present"; return 1; }
  echo "K flag OFF, no K tool lock, no K tool temp file"
}
k_busy() {   # an active or interrupted K tool run (lock or temp file); a K flag alone is not a run
  [ ! -e "$(dirname "$WEB")/.omochix-k-tool.lock" ] || { echo "K tool lock present"; return 1; }
  [ "$(ls -a "$WEB" 2>/dev/null | grep -c '^\\.omochix-k-tmp-')" = 0 ] || { echo "K tool temp file present"; return 1; }
  echo "no K tool lock, no K tool temp file"
}
flag_state() {   # OFF | ON (a regular empty file) | INVALID ; the theme tools never create or remove the flag
  local f="$WEB/.omx-design-demo-off"
  if [ -L "$f" ]; then echo INVALID; elif [ ! -e "$f" ]; then echo OFF; elif [ -f "$f" ] && [ ! -s "$f" ]; then echo ON; else echo INVALID; fi
}
deploy_running() {   # another deploy of this user still running (prints the matching process lines)
  ps -u "$(id -u)" -o args= 2>/dev/null | grep -E 'prod-deploy-remote-1333k[.]sh|deploy[.]py (preflight|lock|backup|apply|verify|unlock)'
}
tree_check() {   # tree_check <1333|1332> : the whole theme folder must be exactly that state (294 files)
  "$PY" -I -c '
import hashlib, json, os, sys
root, state = sys.argv[1], sys.argv[2]
man = {l[66:].rstrip("\\n"): l[:64] for l in open("@MNAME@", encoding="utf-8") if l.strip()}
plan = json.load(open("release-plan.json"))
want = dict(man)
if state == "1332":
    for s in plan["steps"]:
        if s["package"] == "theme" and s["action"] == "replace": want[s["path"]] = s["old_sha256"]
have = {}
for d, ds, fs in os.walk(root):
    for f in fs + [x for x in ds if os.path.islink(os.path.join(d, x))]:
        full = os.path.join(d, f); rel = os.path.relpath(full, root)
        have[rel] = "symlink" if os.path.islink(full) else hashlib.sha256(open(full, "rb").read()).hexdigest()
missing = sorted(set(want) - set(have)); extra = sorted(set(have) - set(want)); changed = sorted(k for k in want if k in have and want[k] != have[k])
print("theme vs %s: %d files, expected %d, missing %d, changed %d, extra %d" % (state, len(have), len(want), len(missing), len(changed), len(extra)))
for k in (missing + changed + extra)[:20]: print("  theme differs: " + k)
sys.exit(1 if (missing or changed or extra) else 0)' "$THEME_DIR" "$1" </dev/null
}
'''
def common(want_states_note):
    return (COMMON_HEAD.replace('@PSHA@', PSHA).replace('@PY_BLOCK@', PY_BLOCK.rstrip('\n') + '\n')
            .replace('@WANT_LIST@', json.dumps([n for n in BUNDLE_LIST]).replace('"', '"'))
            .replace('@CORE_BLOCK@', CORE_BLOCK).replace('@HT_BLOCK@', HT_BLOCK).replace('@MNAME@', MNAME))

# ------------------------------------------------------------------ deploy (server side)
DEPLOY_REMOTE = '''#!/usr/bin/env bash
# Theme 1.33.3 (@LABEL@) - server side of the K-AWARE production deploy on top of 1.33.2. Generated by tools/release/ops/gen-kit-1333.py from the
# reviewed prod-deploy-remote-1332.sh (Core list, bundle check) and the K-aware rollback copy k5 (root .htaccess state check).
# 3 steps, all replace: assets/data/design/catalog.json, inc/design-library.php, style.css last (294 files before and after).
# Preconditions (every one is checked here, on the server, before any write; any failure stops with nothing written):
#   bundle and plan pinned; Core unchanged; the 1.33.2 staging folder's backup and zip intact (source of a further rollback);
#   root .htaccess exactly P0P1+K (K v3 block, no full close) - recorded and required byte-identical after; K flag OFF, no K tool
#   lock or temp file; the whole theme exactly 1.33.2 (294 files); no release lock.
# Writes: deploy.py only (one file at a time: temp file, fsync, re-hash, rename; style.css last). The root .htaccess, the K flag,
# Core, the database, caches and OPcache are never touched. On a failed apply: STOP, lock kept, no rollback (separate approval: G2-1333).
# Runs inside the new staging folder (outside ~/web) that the launcher created and filled.
@COMMON@
echo "== 1a. the plan is built from a release commit (review F-5)"
if "$PY" -I -c 'import json,re,sys; c=json.load(open("release-plan.json")).get("commit",""); sys.exit(0 if re.fullmatch(r"[0-9a-f]{40}", c) else 1)' </dev/null; then echo "plan commit: a release commit"
elif [ -n "${OMX_QA:-}" ]; then echo "plan commit: LOCAL candidate - accepted only because this is a QA copy"
else stop "the plan is a LOCAL candidate, not built from a release commit: rebuild the bundle from the merge commit (nothing written)"; fi
echo "== 1b. Core (must be unchanged)"
core_check "$CORE_DIR" || stop "Core is not in the checked production state (nothing written)"

OLD_REL="$HOME/@STAGE2@"
echo "== 1c. the 1.33.2 staging folder: backup (5 files of 1.33.1) and the 1.33.2 zip (read-only)"
"$PY" -I -c '
import hashlib, json, os, sys
r = sys.argv[1]; d = os.path.join(r, "backup")
want = json.loads(sys.argv[2])
if os.path.islink(d) or not os.path.isdir(d): print("1.33.2 backup folder missing or a symlink"); sys.exit(1)
rows = {}
for line in open(os.path.join(d, "MANIFEST.sha256"), encoding="utf-8"):
    p = line.rstrip("\\n").split("  ")
    if len(p) != 3: print("1.33.2 backup manifest is malformed"); sys.exit(1)
    rows[p[2]] = p[0]
if rows != want: print("1.33.2 backup manifest is not the recorded one"); sys.exit(1)
for rel, h in want.items():
    f = os.path.join(d, hashlib.sha256(rel.encode()).hexdigest()[:32] + "-" + os.path.basename(rel))
    if os.path.islink(f) or hashlib.sha256(open(f, "rb").read()).hexdigest() != h: print("1.33.2 backup file differs: " + rel); sys.exit(1)
z = os.path.join(r, "omochix-theme-1.33.2.zip")
if os.path.islink(z) or not os.path.isfile(z) or hashlib.sha256(open(z, "rb").read()).hexdigest() != "4e5efa60dea1d6cece5f2eaf7f595fb74e1b18dad31fef86f0cd87f13fc6ab30":
    print("the 1.33.2 release zip is missing or not the recorded one"); sys.exit(1)
print("1.33.2 backup: %d/%d files match; 1.33.2 zip: the recorded one" % (len(want), len(want)))' "$OLD_REL" '@OLD2@' </dev/null || stop "the 1.33.2 backup or zip is not intact (nothing written)"

echo "== 1d. root .htaccess: must be exactly P0P1+K (K v3), recorded for the after-check"
out=$(ht_state) || stop "the root .htaccess is not a valid P0/P1 state (nothing written)"
case "${out%% *}" in P0P1+K) ;; *) stop "the root .htaccess state is ${out%% *}, not P0P1+K (nothing written)" ;; esac
HT_BEFORE="$out"; echo "root .htaccess state: P0P1+K (${out##* })" | cut -c1-90
echo "== 1d2. K flag and K tool traces"
k_idle || stop "the K flag or a K tool trace is present: a K stop may be in force (nothing written)"
echo "== 1e. whole theme folder = 1.33.2 (294 files)"
tree_check 1332 || stop "the theme folder is not exactly 1.33.2 (nothing written)"

echo "== 2. status (before)"
st=$(DP status "${P[@]}"); rc=$?
printf '%s\\n' "$st" | awk 'NF==3 {print $2}' | sort | uniq -c
[ $rc = 0 ] || stop "status failed: $(printf '%s' "$st" | tail -1 | m)"
printf '%s\\n' "$st" | grep -qx 'lock: none' || stop "a release lock already exists"
[ "$(printf '%s\\n' "$st" | awk 'NF==3 && $2!="production"' | wc -l | tr -d ' ')" = 0 ] || stop "production is not in the 1.33.2 state for every step"
echo "== 3. preflight"
out=$(DP preflight "${P[@]}" --dist . "${V[@]}"); rc=$?; printf '%s\\n' "$out" | m
[ $rc = 0 ] && printf '%s\\n' "$out" | grep -qx 'preflight: PASS' || stop "preflight did not pass (nothing written, no lock)"
echo "== 4. lock"
out=$(DP lock "${P[@]}" --confirm IH-LOCK); rc=$?
token=$(printf '%s\\n' "$out" | sed -n 's/^lock: created; token \\([0-9a-f]\\{32\\}\\)$/\\1/p')
[ $rc = 0 ] && [ -n "$token" ] || stop "lock failed: $(printf '%s\\n' "$out" | grep -v token | m)"
printf '%s\\n' "$token" > .release-token
echo "lock: created (token saved in .release-token, not shown)"
echo "== 5. backup"
out=$(DP backup "${P[@]}" --dist . "${V[@]}" --token "$token" --backup "$PWD/backup" --log "$PWD/deploy-audit.jsonl" --confirm IH-BACKUP); rc=$?
printf '%s\\n' "$out" | m | tail -3
[ $rc = 0 ] || stop "backup failed (lock kept, nothing applied)"
grep -q '"result": "verified", "files": 3' deploy-audit.jsonl || stop "backup is not verified for 3 files (lock kept, nothing applied)"
echo "backup: verified, 3 files (the 3 replaced 1.33.2 files)"
echo "== 5b. K flag and root .htaccess still unchanged before the first write"
k_idle >/dev/null || stop "the K flag appeared before the apply (lock kept, nothing applied)"
[ "$(ht_state)" = "$HT_BEFORE" ] || stop "the root .htaccess changed before the apply (lock kept, nothing applied)"
echo "== 6. apply (3 steps: catalog.json, inc/design-library.php, style.css last)"
out=$(DP apply "${P[@]}" --dist . "${V[@]}" --token "$token" --backup "$PWD/backup" --log "$PWD/deploy-audit.jsonl" --confirm IH-APPLY); rc=$?
printf '%s\\n' "$out" | m | tail -5
if [ $rc != 0 ]; then
  echo "status after the stop:"; DP status "${P[@]}" | awk 'NF==3 {print $2}' | sort | uniq -c
  stop "apply stopped (lock kept). No rollback was run: it needs the operator's approval (G2-1333 works from a partial apply)"
fi
echo "== 7. verify"
out=$(DP verify "${P[@]}" --want release); rc=$?; printf '%s\\n' "$out" | m | tail -3
[ $rc = 0 ] && printf '%s\\n' "$out" | grep -qx 'verify release: PASS' || stop "verify release failed (lock kept). No rollback was run: it needs the operator's approval"
echo "== 8. unlock"
out=$(DP unlock "${P[@]}" --token "$token" --confirm IH-UNLOCK); rc=$?; printf '%s\\n' "$out" | m
[ $rc = 0 ] || stop "unlock failed (the release itself verified)"
echo "== 9. status (after)"
DP status "${P[@]}" | awk 'NF==3 {print $2}' | sort | uniq -c
n=$(grep -c '"action": "\\(add\\|replace\\)"' deploy-audit.jsonl); echo "steps applied (from the audit log): $n"
[ "$n" = 3 ] || echo "WARNING: expected 3 steps (3 replace), the audit log shows $n"
echo "== 9b. whole theme folder = 1.33.3 (294 files)"
tree_check 1333 || { echo "WARNING: the theme folder is not exactly 1.33.3 after the deploy - investigate (no rollback was run)"; echo "RESULT DEPLOYED-THEME-DIFFERS"; exit 4; }
echo "== 10. Core after the deploy"
core_check "$CORE_DIR" || { echo "WARNING: Core changed during the deploy - investigate (no rollback was run)"; echo "RESULT DEPLOYED-CORE-CHANGED"; exit 4; }
echo "== 11. root .htaccess and K after the deploy"
[ "$(ht_state)" = "$HT_BEFORE" ] && echo "root .htaccess: byte-identical (P0P1+K)" || { echo "WARNING: the root .htaccess changed during the deploy - investigate"; echo "RESULT DEPLOYED-HTACCESS-CHANGED"; exit 4; }
k_idle || { echo "WARNING: the K flag or a K tool trace appeared during the deploy - investigate"; echo "RESULT DEPLOYED-K-CHANGED"; exit 4; }
echo "NOT done (not approved): OPcache reset, LiteSpeed / accelerator cache purge, permalink save, redirect or DB changes"
echo "NEXT: G1-1333 (read-only), then http-check-1333.py MANIFEST-1.33.3 1.33.3 (rendered version), then the post-apply browser QA"
echo "RESULT DEPLOYED"
'''.replace('@COMMON@', common('')).replace('@STAGE2@', STAGE2).replace('@OLD2@', json.dumps(OLD2, separators=(',', ':')))
REMOTE_SHA = put('bundle/ops/prod-deploy-remote-1333k.sh', DEPLOY_REMOTE)

LAUNCH_DEPLOY = '''#!/bin/bash
# Production deploy of Theme 1.33.3 (@LABEL@; the official bundle of that release commit)
# on top of 1.33.2 with K v3 installed: 3 replace steps. K-AWARE: the server script requires the root .htaccess to be
# exactly P0P1+K and the K flag OFF, and leaves both byte-identical. Run from Terminal.app ONLY after the operator's explicit approval
# for this run (this file being here is not an approval). The connection is NOT written here: OMX_SSH_DEST / OMX_SSH_PORT in the
# operator's Terminal; the SSH password is typed, never stored. One SSH session: the bundle goes as a tar stream into a NEW folder
# outside ~/web (~/@STAGE3@); the server script then checks everything again. Confirmation phrase: THEME-APPLY-1333.
set -u
B=$(cd "$(dirname "$0")/.." && pwd)
L=$B/operator/logs
PLAN=@PSHA@
DEPLOY=718fe434b9b3867c2b776e2b47311a6be95f20e038c72f07a3e09387442b4586
REMOTE=@REMOTE_SHA@
SUMS=@SUMS_SHA@   # SHA-256 of SHA256SUMS itself
ZIP=@ZSHA@
FILES=(@FILES@)
h() { shasum -a 256 "$1" | cut -c1-64; }
[ -n "${OMX_SSH_DEST:-}" ] && [ -n "${OMX_SSH_PORT:-}" ] || { echo "STOP: set OMX_SSH_DEST and OMX_SSH_PORT in this Terminal first"; exit 1; }
[[ "$OMX_SSH_DEST" =~ ^[A-Za-z0-9._][A-Za-z0-9._-]*@[A-Za-z0-9.][A-Za-z0-9.-]*$ ]] || { echo "STOP: OMX_SSH_DEST must look like user@host"; exit 1; }
[[ "$OMX_SSH_PORT" =~ ^[0-9]{1,5}$ ]] || { echo "STOP: OMX_SSH_PORT must be a number"; exit 1; }
cd "$B/bundle" || { echo "STOP: bundle folder missing"; exit 1; }
[ "$(h SHA256SUMS)" = "$SUMS" ] || { echo "STOP: SHA256SUMS is not the recorded one"; exit 1; }
shasum -a 256 -c SHA256SUMS >/dev/null 2>&1 || { echo "STOP: the bundle does not match SHA256SUMS"; exit 1; }
[ "$(h release-plan.json)" = "$PLAN" ] || { echo "STOP: release-plan.json is not the approved plan"; exit 1; }
[ "$(h deploy.py)" = "$DEPLOY" ] || { echo "STOP: deploy.py is not the verified tool"; exit 1; }
[ "$(h omochix-theme-1.33.3.zip)" = "$ZIP" ] || { echo "STOP: the zip is not the recorded 1.33.3 zip"; exit 1; }
[ "$(h ops/prod-deploy-remote-1333k.sh)" = "$REMOTE" ] || { echo "STOP: the server script changed since review"; exit 1; }
mkdir -p -m 700 "$L"
LOCK=$L/.deploy-launcher.lock
mkdir "$LOCK" 2>/dev/null || { echo "STOP: another deploy launcher is running (or was interrupted: check, then remove $LOCK)"; exit 1; }
trap 'rmdir "$LOCK"' EXIT
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT=$L/deploy1333-$STAMP-out.txt; ERR=$L/deploy1333-$STAMP-err.txt; SSHLOG=$L/deploy1333-$STAMP-ssh.log
for f in "$OUT" "$ERR" "$SSHLOG"; do [ -e "$f" ] && { echo "STOP: $f exists (wait a second)"; exit 1; }; done
echo "Bundle verified: SHA256SUMS 8/8, plan ${PLAN:0:16}..., zip ${ZIP:0:16}..., deploy.py ${DEPLOY:0:16}..., server script ${REMOTE:0:16}..."
printf 'Type THEME-APPLY-1333 to continue (anything else stops): '
IFS= read -r typed || typed=""
echo
[ "$typed" = "THEME-APPLY-1333" ] || { echo "STOP: the confirmation phrase did not match (nothing sent)"; exit 1; }
RCMD='set -u; d="$HOME/@STAGE3@"; if [ -e "$d" ]; then echo "STOP: the staging folder already exists"; echo "RESULT STOPPED"; exit 3; fi; umask 077; mkdir "$d" && cd "$d" && tar -xf - && bash --noprofile --norc ops/prod-deploy-remote-1333k.sh'
echo "Started: $(date '+%H:%M:%S'). Type the SSH password within about 1 minute."
echo "This WRITES to production: 3 theme files (catalog.json, inc/design-library.php, style.css last). The root .htaccess (P0P1+K), the K flag,"
echo "Core, the DB, caches and OPcache are not touched; the server script checks them before and after."
COPYFILE_DISABLE=1 tar --format ustar --no-mac-metadata --no-xattrs -cf - "${FILES[@]}" ops/prod-deploy-remote-1333k.sh \\
| ssh -o ControlMaster=no -o ControlPath=none -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o HostKeyAlgorithms=rsa-sha2-512,rsa-sha2-256 \\
      -o PubkeyAuthentication=no -o PreferredAuthentications=password -o NumberOfPasswordPrompts=1 \\
      -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=VERBOSE -E "$SSHLOG" -p "$OMX_SSH_PORT" "$OMX_SSH_DEST" \\
      "$RCMD" > "$OUT" 2> "$ERR"
rc=$?
echo "Finished: $(date '+%H:%M:%S')  ssh exit code: $rc"
grep -E '^(RESULT|STOP|WARNING)' "$OUT" || echo "no RESULT line (see $OUT): run G1-1333 before anything else"
exit "$rc"
'''
for k, v in (('@PSHA@', PSHA), ('@REMOTE_SHA@', REMOTE_SHA), ('@SUMS_SHA@', SUMS_SHA), ('@ZSHA@', ZSHA), ('@STAGE3@', STAGE3),
             ('@FILES@', ' '.join(['SHA256SUMS'] + BUNDLE_LIST))):
    LAUNCH_DEPLOY = LAUNCH_DEPLOY.replace(k, v)
put('operator/run-deploy-1333k.sh', LAUNCH_DEPLOY, 0o755)

# ------------------------------------------------------------------ G2-1333 (server side + launcher + test build)
RB_REMOTE = '''#!/usr/bin/env bash
# Theme 1.33.3 ROLLBACK to 1.33.2 - K-AWARE (@LABEL@). Generated by tools/release/ops/gen-kit-1333.py from the reviewed K-aware rollback copy k5.
# Restores exactly the 3 replaced files (style.css first, then inc/design-library.php, catalog.json) from the backup the 1.33.3 deploy
# made in this staging folder. Works from a partial apply (files still at 1.33.2 are skipped; deploy.py checks each target's SHA-256
# is the 1.33.3 or the 1.33.2 value and each backup file's SHA-256 is the 1.33.2 value before any write).
# STOP conditions (all checked before any write; nothing is restored when one fails):
#   C-1 every planned file is 1.33.3 or 1.33.2 and the rest of the theme is exactly the common 291 files (no foreign change)
#   C-2 the backup holds exactly the 3 files with the 1.33.2 SHA-256 (MANIFEST and contents)
#   C-3 the root .htaccess is P0P1 or P0P1+K (no other block) - never written, byte-identical after
#   C-4 no K tool run is active or interrupted (no K tool lock or temp file) and the K flag path is not INVALID. A K stop in force
#       (flag ON) is ALLOWED and kept: the rollback must work while the demos are stopped (review F-1); the flag is never created or
#       removed here and must be unchanged after
#   C-5 the launcher confirmed over HTTP that the Design Library publish gate is closed (OMX_GATE_PRECHECK)
#   C-6 no release lock, or exactly this release's lock kept by a STOPPED 1.33.3 apply (its token in .release-token, a regular file;
#       deploy.py rejects any other token) while no deploy process is running (review F-2, F-3); the launcher's own lock and a second
#       run in the same folder are refused
# Never: cache purge, OPcache reset, permalink save, DB writes, Core changes, redirect changes, opening a publish gate.
@COMMON@
[ "${OMX_GATE_PRECHECK:-}" = "design-gate-404-confirmed" ] || stop "C-5: the rollback needs the launcher's check that the Design Library publish gate is closed (404)"
echo "== 1b. Core (must be unchanged)"
core_check "$CORE_DIR" || stop "Core is not in the checked production state (nothing restored)"
echo "== C-3. root .htaccess (P0P1 or P0P1+K; recorded for the after-check)"
out=$(ht_state) || stop "C-3: the root .htaccess is not a valid P0/P1 state (nothing restored)"
case "${out%% *}" in P0P1|P0P1+K) ;; *) stop "C-3: the root .htaccess state is ${out%% *} (only P0P1 or P0P1+K; nothing restored)" ;; esac
HT_BEFORE="$out"; echo "root .htaccess state: ${out%% *} (${out##* })" | cut -c1-90
echo "== C-4. K tool traces and the K flag (a K stop in force is allowed and kept)"
k_busy || stop "C-4: a K tool run is active or was interrupted (lock or temp file): check it first (nothing restored)"
FLAG_BEFORE=$(flag_state); [ "$FLAG_BEFORE" != INVALID ] || stop "C-4: the K flag path is INVALID (nothing restored)"
echo "K flag: $FLAG_BEFORE (left as it is)"
echo "== C-2. backup (3 files, 1.33.2 SHA-256)"
[ -d backup ] && [ ! -L backup ] || stop "C-2: no backup folder in this staging folder (nothing restored)"
"$PY" -I -c '
import hashlib, json, os, sys
want = json.loads(sys.argv[1]); d = "backup"
rows = {}
for line in open(os.path.join(d, "MANIFEST.sha256"), encoding="utf-8"):
    p = line.rstrip("\\n").split("  ")
    if len(p) != 3: print("backup manifest is malformed"); sys.exit(1)
    rows[p[2]] = p[0]
if rows != want: print("backup manifest is not exactly the 3 files with the 1.33.2 SHA-256"); sys.exit(1)
for rel, h in want.items():
    f = os.path.join(d, hashlib.sha256(rel.encode()).hexdigest()[:32] + "-" + os.path.basename(rel))
    if os.path.islink(f) or not os.path.isfile(f) or hashlib.sha256(open(f, "rb").read()).hexdigest() != h: print("backup file differs: " + rel); sys.exit(1)
print("backup: 3/3 files are the 1.33.2 files")' '@OLD3@' </dev/null || stop "C-2: the backup is not the verified 1.33.2 backup (nothing restored)"
echo "== C-1. theme state"
"$PY" -I -c '
import hashlib, json, os, sys
root = sys.argv[1]
man = {l[66:].rstrip("\\n"): l[:64] for l in open("@MNAME@", encoding="utf-8") if l.strip()}
plan = json.load(open("release-plan.json"))
old = {s["path"]: s["old_sha256"] for s in plan["steps"]}
have = {}
for d, ds, fs in os.walk(root):
    for f in fs + [x for x in ds if os.path.islink(os.path.join(d, x))]:
        full = os.path.join(d, f); rel = os.path.relpath(full, root)
        have[rel] = "symlink" if os.path.islink(full) else hashlib.sha256(open(full, "rb").read()).hexdigest()
bad = sorted(set(man) ^ set(have)) + sorted(k for k in man if k in have and have[k] != man[k] and have[k] != old.get(k))
n3 = sum(1 for k in old if have.get(k) == man[k])
print("theme: %d files; planned files at 1.33.3: %d of 3; unexpected differences: %d" % (len(have), n3, len(bad)))
for b in bad[:20]: print("  unexpected: " + b)
sys.exit(1 if bad else 0)' "$THEME_DIR" </dev/null || stop "C-1: the theme has a change that is neither 1.33.3 nor 1.33.2 (nothing restored)"
echo "== C-6. status (before)"
st=$(DP status "${P[@]}"); rc=$?
printf '%s\\n' "$st" | awk 'NF==3 {print $2}' | sort | uniq -c
[ $rc = 0 ] || stop "status failed"
[ "$(printf '%s\\n' "$st" | awk 'NF==3 && $2!="production" && $2!="release"' | wc -l | tr -d ' ')" = 0 ] || stop "C-1: a planned file is neither 1.33.2 nor 1.33.3 (nothing restored)"
echo "== 3. lock"
if printf '%s\\n' "$st" | grep -qx 'lock: none'; then
  out=$(DP lock "${P[@]}" --confirm IH-LOCK); rc=$?
  token=$(printf '%s\\n' "$out" | sed -n 's/^lock: created; token \\([0-9a-f]\\{32\\}\\)$/\\1/p')
  [ $rc = 0 ] && [ -n "$token" ] || stop "lock failed"
  printf '%s\\n' "$token" > .rollback-token; echo "lock: created (token saved in .rollback-token, not shown)"
elif printf '%s\\n' "$st" | grep -qx 'lock: held' && [ -f .release-token ] && [ ! -L .release-token ]; then
  running=$(deploy_running); [ -z "$running" ] || stop "C-6: a deploy process is still running; let it finish or stop first (nothing restored)"
  # A stopped 1.33.3 apply keeps its lock and its token in this staging folder; deploy.py refuses unlock while files are mixed, so the
  # rollback runs under that same lock. deploy.py rejects a token that does not match the lock (nothing written).
  token=$(tr -dc '0-9a-f' < .release-token | cut -c1-32)
  [ ${#token} = 32 ] || stop "C-6: .release-token is not a lock token (nothing restored)"
  echo "lock: held by this release's stopped apply; its kept token (.release-token) is used (not shown)"
else
  stop "C-6: a release lock exists that is not this release's kept deploy lock (nothing restored)"
fi
echo "== 4. rollback (3 files in the plan's rollback order: style.css, inc/design-library.php, catalog.json)"
out=$(DP rollback "${P[@]}" "${V[@]}" --token "$token" --backup "$PWD/backup" --log "$PWD/rollback-audit.jsonl" --confirm IH-ROLLBACK); rc=$?
printf '%s\\n' "$out" | m | tail -3
[ $rc = 0 ] || stop "rollback stopped (lock kept)"
echo "== 5. verify production (1.33.2 for the 3 files)"
out=$(DP verify "${P[@]}" --want production); rc=$?; printf '%s\\n' "$out" | m | tail -2
[ $rc = 0 ] && printf '%s\\n' "$out" | grep -qx 'verify production: PASS' || stop "verify production failed (lock kept)"
echo "== 6. unlock"
out=$(DP unlock "${P[@]}" --token "$token" --confirm IH-UNLOCK); rc=$?; printf '%s\\n' "$out" | m   # M-2: deploy.py's own exit code
[ $rc = 0 ] || { echo "WARNING: the 3 files are restored and verified, but the release lock could NOT be removed (it is still held): investigate before any deploy or rollback"; echo "RESULT ROLLED-BACK-LOCK-KEPT"; exit 4; }
echo "== 6b. whole theme folder = 1.33.2 (294 files)"
tree_check 1332 || { echo "WARNING: the theme is not exactly 1.33.2"; echo "RESULT ROLLED-BACK-THEME-DIFFERS"; exit 4; }
echo "== 7. Core after the rollback"
core_check "$CORE_DIR" || { echo "WARNING: Core changed - investigate"; echo "RESULT ROLLED-BACK-CORE-CHANGED"; exit 4; }
echo "== 8. root .htaccess and K after the rollback"
[ "$(ht_state)" = "$HT_BEFORE" ] && echo "root .htaccess: byte-identical to before the rollback (${HT_BEFORE%% *})" || { echo "WARNING: the root .htaccess changed - investigate"; echo "RESULT ROLLED-BACK-HTACCESS-CHANGED"; exit 4; }
# N-1: the rollback's own success is decided above (verify production, the whole theme = 1.33.2, Core, root .htaccess byte-identical).
# The K flag belongs to the K launchers: this script never creates or removes it, and a change made by W2 / W3 while the rollback ran
# is reported, not judged as a failed rollback. Only an INVALID flag path afterwards (not a state any K tool makes) is a warning.
FLAG_AFTER=$(flag_state)
case "$FLAG_BEFORE>$FLAG_AFTER" in
  "OFF>OFF") echo "K flag: OFF (unchanged)" ;;
  "ON>ON")   echo "NOTE: the K stop is still in force (flag ON, unchanged): run W3 when the operator decides; the 10-minute limit still applies" ;;
  "ON>OFF")  echo "NOTE: the K flag was removed while the rollback ran (W3 by the operator; this rollback never removes it): the K stop has ended" ;;
  "OFF>ON")  echo "NOTE: the K flag was set while the rollback ran (W2 by the operator; this rollback never creates it): a K stop is now in force" ;;
  *)         echo "WARNING: the K flag path is $FLAG_AFTER after the rollback (was $FLAG_BEFORE; not a state the K tools make) - the theme rollback itself verified; check K with G1"
             echo "RESULT ROLLED-BACK-K-FLAG-INVALID"; exit 4 ;;
esac
k_busy >/dev/null || echo "NOTE: a K tool run is in progress or was interrupted (lock or temp file present now): check K with G1 (the theme rollback itself verified)"
echo "NOT done (not approved): OPcache reset, LiteSpeed / accelerator cache purge, permalink save, redirect or DB changes"
echo "NEXT: G1 rev3 (1.33.2) and http-check-1333.py MANIFEST-1.33.2 1.33.2 (rendered version 1.33.2)"
echo "RESULT ROLLED-BACK (exactly the 294 files of 1.33.2)"
'''.replace('@COMMON@', common('')).replace('@OLD3@', json.dumps({'themes/omochix-theme/' + p: man2[p] for p in CHANGED}, separators=(',', ':'))).replace('@MNAME@', MNAME)
RB_SHA = put('g2/prod-rollback-remote-1333k.sh', RB_REMOTE)
GATE_SHA = put('g2/design-gate-404-check.py', GATE)

LAUNCH_RB = '''#!/bin/bash
# G2-1333 - K-AWARE ROLLBACK of Theme 1.33.3 to 1.33.2 on production (@LABEL@). THIS WRITES TO
# PRODUCTION (3 theme files). Run from Terminal.app ONLY with the operator's separate approval of a theme rollback for this run.
# The server script restores only the 3 replaced files from the 1.33.3 deploy's backup in ~/@STAGE3@ and never writes the root
# .htaccess (P0P1 or P0P1+K, byte-identical after), the K flag, Core, the DB, caches or OPcache. STOP conditions C-1..C-6: see the
# server script. The publish gate is checked over HTTP first (GET only; @GATE_NOTE@): with the gate open the rollback is refused
# (decide first with the operator whether to set the design page to draft). Confirmation phrase: THEME-ROLLBACK-1333.
set -u
B=$(cd "$(dirname "$0")/.." && pwd)
L=$B/operator-g2/logs
RB=$B/g2/prod-rollback-remote-1333k.sh
WANT=@RB_SHA@
GATE=@GATE_PATH@
GATE_WANT=@GATE_SHA@
h() { shasum -a 256 "$1" | cut -c1-64; }
[ -n "${OMX_SSH_DEST:-}" ] && [ -n "${OMX_SSH_PORT:-}" ] || { echo "STOP: set OMX_SSH_DEST and OMX_SSH_PORT in this Terminal first"; exit 1; }
[[ "$OMX_SSH_DEST" =~ ^[A-Za-z0-9._][A-Za-z0-9._-]*@[A-Za-z0-9.][A-Za-z0-9.-]*$ ]] || { echo "STOP: OMX_SSH_DEST must look like user@host"; exit 1; }
[[ "$OMX_SSH_PORT" =~ ^[0-9]{1,5}$ ]] || { echo "STOP: OMX_SSH_PORT must be a number"; exit 1; }
[ -f "$RB" ] && [ "$(h "$RB")" = "$WANT" ] || { echo "STOP: the rollback script is missing or changed since review"; exit 1; }
[ -f "$GATE" ] && [ "$(h "$GATE")" = "$GATE_WANT" ] || { echo "STOP: the publish-gate check is missing or changed since review"; exit 1; }
mkdir -p -m 700 "$L"
LOCK=$L/.g2-launcher.lock
mkdir "$LOCK" 2>/dev/null || { echo "STOP: another G2 launcher is running (or was interrupted: check, then remove $LOCK)"; exit 1; }
trap 'rmdir "$LOCK"' EXIT
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT=$L/rollback1333k-$STAMP-out.txt; ERR=$L/rollback1333k-$STAMP-err.txt; SSHLOG=$L/rollback1333k-$STAMP-ssh.log
for f in "$OUT" "$ERR" "$SSHLOG"; do [ -e "$f" ] && { echo "STOP: $f exists (wait a second)"; exit 1; }; done
printf 'Type THEME-ROLLBACK-1333 to continue (anything else stops): '
IFS= read -r typed || typed=""
echo
[ "$typed" = "THEME-ROLLBACK-1333" ] || { echo "STOP: the confirmation phrase did not match (nothing sent)"; exit 1; }
python3 -I "$GATE" "$HOME/omochix-r7-p0p1-env/conf/.origin" || { echo "STOP: C-5 the Design Library publish gate is not confirmed closed (or could not be checked) - nothing sent"; exit 1; }
RCMD='set -u; d="$HOME/@STAGE3@"; [ -d "$d" ] || { echo "STOP: no 1.33.3 staging folder"; echo "RESULT STOPPED"; exit 3; }; cd "$d" || exit 3; [ -e ops/prod-rollback-remote-1333k.sh ] && { echo "STOP: a rollback script is already there (a previous run: check its result first)"; echo "RESULT STOPPED"; exit 3; }; umask 077; cat > ops/prod-rollback-remote-1333k.sh && OMX_GATE_PRECHECK=design-gate-404-confirmed bash --noprofile --norc ops/prod-rollback-remote-1333k.sh'
echo "Verified: rollback script ${WANT:0:16}..., gate check ${GATE_WANT:0:16}...; publish gate closed."
echo "Started: $(date '+%H:%M:%S'). Type the SSH password within about 1 minute."
echo "This WRITES to production: restores 3 theme files to 1.33.2. The root .htaccess, the K flag and Core are checked, not written."
ssh -o ControlMaster=no -o ControlPath=none -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o HostKeyAlgorithms=rsa-sha2-512,rsa-sha2-256 \\
    -o PubkeyAuthentication=no -o PreferredAuthentications=password -o NumberOfPasswordPrompts=1 \\
    -o ConnectTimeout=20 -o ServerAliveInterval=30 -o LogLevel=VERBOSE -E "$SSHLOG" -p "$OMX_SSH_PORT" "$OMX_SSH_DEST" \\
    "$RCMD" < "$RB" > "$OUT" 2> "$ERR"
rc=$?
echo "Finished: $(date '+%H:%M:%S')  exit code: $rc"
if grep -qE '^RESULT ' "$OUT"; then grep -E '^(RESULT|STOP|WARNING|NOTE|root \\.htaccess)' "$OUT" | cut -c1-170; else echo "no RESULT line came back (see $OUT and $ERR): run G1-1333 and inspect before anything else"; [ "$rc" = 0 ] && rc=5; fi
exit "$rc"
'''
prod = (LAUNCH_RB.replace('@RB_SHA@', RB_SHA).replace('@GATE_PATH@', '$B/g2/design-gate-404-check.py').replace('@GATE_SHA@', GATE_SHA)
        .replace('@GATE_NOTE@', 'the check accepts only the recorded production origin').replace('@STAGE3@', STAGE3))
put('operator-g2/run-rollback-1333k.sh', prod, 0o755)
STUB = (b'#!/usr/bin/env python3\n# TEST ONLY (G2-1333 mock tests): stands in for design-gate-404-check.py, which can only reach production.\n'
        b'# Reads no origin and sends nothing. Answers CLOSED, or NOT CONFIRMED when OMX_TEST_GATE=open.\nimport os, sys\n'
        b"ok = os.environ.get('OMX_TEST_GATE') != 'open'\nprint('Design Library publish gate (TEST STUB): %s' % ('CLOSED (all 404)' if ok else 'NOT CONFIRMED CLOSED'))\nsys.exit(0 if ok else 1)\n")
STUB_SHA = put('g2test/gate-stub.py', STUB)
test = (LAUNCH_RB.replace('@RB_SHA@', RB_SHA).replace('@GATE_PATH@', '$B/g2test/gate-stub.py').replace('@GATE_SHA@', STUB_SHA)
        .replace('@GATE_NOTE@', 'TEST BUILD: local stub, never production').replace('@STAGE3@', STAGE3))
test = test.replace('#!/bin/bash\n', '#!/bin/bash\n# TEST BUILD - NOT FOR PRODUCTION: the publish-gate check is a local stub. Mode 0644; run with "bash <file>".\n[ "${OMX_G2_TESTBUILD:-}" = mock-only ] || { echo "STOP: this is the G2-1333 TEST BUILD (mock tests only)"; exit 1; }\n', 1)
put('g2test/run-rollback-1333k.TESTBUILD.sh', test, 0o644)

# ------------------------------------------------------------------ G1-1333 (theme add-on + launcher + audit copy)
THEME_PY = r'''import hashlib, os, sys
root = sys.argv[1]
def man(t):
    return {l.split('  ', 1)[1]: l.split('  ', 1)[0] for l in t.strip().splitlines()}
m3, m2 = man(MAN3), man(MAN2)
if not os.path.isdir(root) or os.path.islink(root):
    print('RESULT UNVERIFIED T1 theme folder missing or a symlink'); sys.exit(0)
have, links, unread = {}, [], []
for d, dirs, files in os.walk(root, followlinks=False):
    for n in dirs + files:
        if os.path.islink(os.path.join(d, n)): links.append(os.path.relpath(os.path.join(d, n), root))
    for n in files:
        p = os.path.join(d, n); rel = os.path.relpath(p, root)
        if os.path.islink(p): continue
        try:
            with open(p, 'rb') as fh: have[rel] = hashlib.sha256(fh.read()).hexdigest()
        except OSError: unread.append(rel)
def diff(w):
    return sorted(set(w) ^ set(have)) + sorted(k for k in w if k in have and have[k] != w[k])
d3, d2 = diff(m3), diff(m2)
planned = sorted(k for k in m3 if m3[k] != m2.get(k))
n3 = sum(1 for k in planned if have.get(k) == m3[k]); n2 = sum(1 for k in planned if have.get(k) == m2[k])
other = [k for k in d3 if k not in planned or have.get(k) not in (m3.get(k), m2.get(k))]
print('theme: files=%d symlinks=%d unreadable=%d; vs 1.33.3: differences %d; vs 1.33.2: differences %d; the 3 planned files: %d at 1.33.3, %d at 1.33.2' % (len(have), len(links), len(unread), len(d3), len(d2), n3, n2))
for k in (other + links)[:10]: print('DIFFERS %s' % k)
if unread: print('RESULT UNVERIFIED T1 %d theme files could not be read' % len(unread))
elif not d3 and not links: print('RESULT PASS T1 theme is exactly the 1.33.3 file set (294/294, manifest 797fa5cf...)')
elif not d2 and not links: print('RESULT FAIL T1 theme is exactly 1.33.2 (3a1b2f77...): 1.33.3 is not applied')
elif not other and not links: print('RESULT FAIL T1 theme is a MIX: %d of the 3 planned files at 1.33.3, %d at 1.33.2 (a stopped apply or rollback)' % (n3, n2))
else: print('RESULT FAIL T1 theme is neither 1.33.3 nor 1.33.2 (%d unexpected differences)' % (len(other) + len(links)))
'''.replace('MAN3', repr(MAN3.decode())).replace('MAN2', repr(MAN2.decode()))
assert "'''" not in THEME_PY
ADDON = ('# G1-1333 add-on: READ-ONLY check that the theme is exactly Theme 1.33.3 (294 files, manifest 797fa5cf...), telling 1.33.2\n'
         '# (3a1b2f77...) and a mix of the two apart. Runs before the reviewed audit copy k5 in the same "bash -s" stream; defines only KT_*\n'
         '# names, never exits, writes nothing (python3 -I, stdin /dev/null).\n'
         'echo "== T1. Theme 1.33.3 file set (G1-1333 add-on, read-only)"\n'
         "KT_PY=''; for KT_P in /usr/local/bin/python3 /usr/bin/python3; do [ -z \"$KT_PY\" ] && [ -x \"$KT_P\" ] && KT_PY=$KT_P; done\n"
         "KT_SRC='" + THEME_PY.replace("'", "'\\''") + "'\n"
         'if [ -z "$KT_PY" ]; then echo "RESULT UNVERIFIED T1 no python3 at the fixed paths"; else "$KT_PY" -I -c "$KT_SRC" "${OMX_WEB:-$HOME/web}/wp-content/themes/omochix-theme" </dev/null; fi\n'
         'unset KT_PY KT_P KT_SRC\n')
ADDON_SHA = put('g1/k-theme-1333-check.sh', ADDON)
put('g1/prod-readonly-audit-1332k5.sh', AUD5)
L1 = KAUD
heads = L1[:L1.index('set -u\n')]
new_head = ('#!/bin/bash\n# G1-1333 - READ-ONLY K-aware audit of production for Theme 1.33.3 (@LABEL@). Generated by\n'
            '# tools/release/ops/gen-kit-1333.py from the reviewed G1 rev3 (run-kaudit.sh bba66a38...): only the theme add-on changed (T1 = the 1.33.3 file set;\n'
            '# it names 1.33.2 and a 1.33.2/1.33.3 mix explicitly). The verdict logic, the audit copy k5 (72178e2a...) and the ssh options are\n'
            '# the reviewed ones. Writes NOTHING on the server. Use it AFTER the 1.33.3 apply; before the apply use G1 rev3 (1.33.2).\n'
            '# Verdict (last line): READY_P0P1 | READY_P0P1_K (exit 0, flag OFF) | K_STOP_ACTIVE (exit 3) | K_STOP_EXPIRED (exit 4) | HOLD (exit 1)\n'
            '# | UNVERIFIED. With 1.33.2 or a mix in place T1 is FAIL, so the verdict is HOLD.\n'
            '# Note: sections 2 and 13 of the audit copy expect the 1.33.1-era file set and FAIL by design (N-8); not used for the verdict.\n')
L1 = new_head + L1[len(heads):]
L1 = L1.replace('ADDON=$B/g1/k-theme-1332-check.sh', 'ADDON=$B/g1/k-theme-1333-check.sh')
L1 = re.sub(r'ADDON_SHA=[0-9a-f]{64}', 'ADDON_SHA=' + ADDON_SHA, L1)
L1 = L1.replace('OUT=$L/kaudit-$STAMP-out.txt; ERR=$L/kaudit-$STAMP-err.txt; SSHLOG=$L/kaudit-$STAMP-ssh.log',
                'OUT=$L/kaudit1333-$STAMP-out.txt; ERR=$L/kaudit1333-$STAMP-err.txt; SSHLOG=$L/kaudit1333-$STAMP-ssh.log')
assert L1.count('k-theme-1333-check.sh') == 1 and L1.count(ADDON_SHA) == 1 and 'kaudit1333-' in L1
put('operator-g1/run-kaudit-1333.sh', L1, 0o755)

# ------------------------------------------------------------------ post-apply HTTP check (derived from http-check-1332.py)
HC = HC2
HC = HC.replace('"""Theme 1.33.2 (G14 PREVIEW) - READ-ONLY public check', '"""Theme 1.33.3 (@LABEL@; derived from http-check-1332.py e96b977c...) - READ-ONLY public check')
HC = HC.replace("OMX_ORIGIN=... python3 -I http-check-1332.py MANIFEST OUT.tsv [VERSION]",
                "OMX_ORIGIN=... python3 -I http-check-1333.py MANIFEST OUT.tsv VERSION   (VERSION 1.33.2 or 1.33.3)\n"
                "  local tests only: OMX_HTTP_QA=local-only OMX_ORIGIN=http://127.0.0.1:PORT (rows are marked QA-LOCAL)")
HC = HC.replace("""    if hashlib.sha256(o.encode()).hexdigest() != ORIGIN_SHA:
        print('STOP: OMX_ORIGIN is not the recorded production origin'); return 2""",
"""    qa = os.environ.get('OMX_HTTP_QA') == 'local-only' and re.match(r'^http://127\\.0\\.0\\.1:[0-9]{2,5}$', o) is not None
    if hashlib.sha256(o.encode()).hexdigest() != ORIGIN_SHA and not qa:
        print('STOP: OMX_ORIGIN is not the recorded production origin'); return 2
    if qa:
        print('QA-LOCAL: throwaway local site, not production')""")
HC = HC.replace("""    want = sys.argv[3] if len(sys.argv) > 3 else '1.33.1'
    if want not in ('1.33.1', '1.33.2'):
        print('STOP: VERSION must be 1.33.1 or 1.33.2'); return 2
    closed_demos = want == '1.33.2'""",
"""    want = sys.argv[3] if len(sys.argv) > 3 else ''
    if want not in ('1.33.2', '1.33.3'):
        print('STOP: VERSION must be 1.33.2 or 1.33.3'); return 2
    closed_demos = True""")
assert HC.count("closed_demos = True") == 1 and 'OMX_HTTP_QA' in HC
HC = HC.replace("rows.append('%s\\t%s\\t%s\\t%s' % (id_, 'PASS' if ok else 'FAIL', path, detail))",
                "rows.append('%s\\t%s\\t%s\\t%s' % (id_, 'PASS' if ok else 'FAIL', path, detail + ('  [QA-LOCAL]' if qa else '')))")
HC = HC.replace("    print('http-check want %s: %s (%d checks, %d FAIL); %d served files vs manifest' % (want, ",
                "    print('%shttp-check want %s: %s (%d checks, %d FAIL); %d served files vs manifest' % ('QA-LOCAL ' if qa else '', want, ")   # review F-4
assert "('QA-LOCAL ' if qa else '', want, " in HC
assert "print('QA-LOCAL: throwaway local site, not production')" in HC and "('  [QA-LOCAL]' if qa else '')" in HC
assert "1.33.1 or 1.33.2" not in HC and HC.count('ORIGIN_SHA = ') == 1
put('operator/http-check-1333.py', HC, 0o644)
print('PLAN', PSHA, 'ZIP', ZSHA, 'MANIFEST', MSHA, 'SUMS', SUMS_SHA)
