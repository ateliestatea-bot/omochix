/**
 * Learn v2 / Motion Composer: the composition model, pure and DOM-free.
 *
 * Mirrors inc/learn-composer.php (omochix_learn_composer_sanitize / _hash /
 * _parse_hash) so a composition round-trips identically on both sides;
 * tests/learn-composer/core-parity.js checks that. Needs learn-params.js
 * (window.omochixMotionParams) for the per-sample parameter rules.
 *
 * Composition: { v: '1', slots: [{ slug, params: {key: value (non-default only)}, target: '', intent: '' }] }
 * Hash payload: "1;pop-in:cycle=1.5,color=ff0000;toast;gradient-shift:angle=45,t=hero"
 */
(function (root, factory) {
    'use strict';
    var api = factory();
    if (typeof module === 'object' && module && module.exports) module.exports = api;
    root.omochixMotionComposerCore = api;
}(typeof window !== 'undefined' ? window : globalThis, function () {
    'use strict';

    var VERSION = '1';
    var MAX_SLOTS = 3;
    var NOTE_MAX = 40;
    var NOTE_RE = /^[\p{L}\p{N} 　・、。，．ー\-_()（）!?！？:：.,\/'"&]{0,40}$/u;
    var KEY_RE = /^[a-z][a-z0-9_]{0,23}$/;

    function sameAsDefault(def, v) {
        return def.type === 'range' ? Number(v) === Number(def['default']) : v === def['default'];
    }

    function sanitizeNote(note) {
        if (typeof note !== 'string') return '';
        note = note.replace(/\s+/g, ' ').trim();
        if (note.length > NOTE_MAX || !NOTE_RE.test(note)) return '';
        return note;
    }

    /**
     * Coerce a raw composition into a valid one against the catalog items
     * ({slug: {params: [...]}}) using the params helpers P (learn-params.js).
     */
    function sanitize(items, P, raw) {
        var out = { v: VERSION, slots: [] };
        var slots = raw && Array.isArray(raw.slots) ? raw.slots : [];
        var seen = {};
        for (var i = 0; i < slots.length && out.slots.length < MAX_SLOTS; i++) {
            var slot = slots[i] || {};
            var slug = typeof slot.slug === 'string' ? slot.slug.toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-+|-+$/g, '') : '';
            var item = slug && items[slug];
            if (!item || seen[slug]) continue; // unknown or repeated samples are dropped
            seen[slug] = true;
            var defs = item.params || [];
            var values = P.sanitize(defs, slot.params && typeof slot.params === 'object' ? slot.params : {});
            var params = {};
            defs.forEach(function (def) {
                if (!sameAsDefault(def, values[def.key])) params[def.key] = values[def.key];
            });
            out.slots.push({ slug: slug, params: params, target: sanitizeNote(slot.target), intent: sanitizeNote(slot.intent) });
        }
        return out;
    }

    /** Hash payload ('' for an empty composition). Expects a sanitized composition. */
    function toHash(items, P, composition) {
        var comp = sanitize(items, P, composition);
        if (!comp.slots.length) return '';
        var segments = [VERSION];
        comp.slots.forEach(function (slot) {
            var defs = items[slot.slug].params || [];
            var pairs = [];
            defs.forEach(function (def) {
                if (!Object.prototype.hasOwnProperty.call(slot.params, def.key)) return;
                var v = slot.params[def.key];
                pairs.push(def.key + '=' + (def.type === 'color' ? String(v).replace(/^#/, '') : def.type === 'range' ? P.formatNumber(v) : v));
            });
            if (slot.target) pairs.push('t=' + rawUrlEncode(slot.target));
            if (slot.intent) pairs.push('i=' + rawUrlEncode(slot.intent));
            segments.push(slot.slug + (pairs.length ? ':' + pairs.join(',') : ''));
        });
        return segments.join(';');
    }

    /** Raw composition from a hash payload; run it through sanitize(). */
    function parseHash(payload) {
        var raw = { slots: [] };
        var segments = String(payload || '').split(';');
        if (segments.shift() !== VERSION) return raw;
        segments.slice(0, MAX_SLOTS).forEach(function (segment) {
            var colon = segment.indexOf(':');
            var slug = colon < 0 ? segment : segment.slice(0, colon);
            var slot = { slug: slug, params: {}, target: '', intent: '' };
            if (colon >= 0) {
                segment.slice(colon + 1).split(',').slice(0, 20).forEach(function (pair) {
                    var eq = pair.indexOf('=');
                    if (eq < 1) return;
                    var key = pair.slice(0, eq);
                    var value = pair.slice(eq + 1, eq + 65);
                    if (key === 't') slot.target = safeDecode(value);
                    else if (key === 'i') slot.intent = safeDecode(value);
                    else if (KEY_RE.test(key)) slot.params[key] = value;
                });
            }
            raw.slots.push(slot);
        });
        return raw;
    }

    /** Like PHP's rawurlencode: encodeURIComponent plus the five characters it leaves alone. */
    function rawUrlEncode(s) {
        return encodeURIComponent(s).replace(/[!'()*]/g, function (c) { return '%' + c.charCodeAt(0).toString(16).toUpperCase(); });
    }

    function safeDecode(s) {
        try { return decodeURIComponent(s); } catch (error) { return ''; }
    }

    function isEmpty(composition) {
        return !composition || !composition.slots || !composition.slots.length;
    }

    /* ---- combined preview (mirrors omochix_learn_composer_preview_document) ---- */

    /** ".omx-slot[data-slot=\"n\"]{--p-a:v;…}" for the slot's non-default CSS params, '' when none. */
    function scopedBlock(P, defs, values, slot) {
        var blocks = P.blocks(defs, values);
        if (!blocks.css) return '';
        return '.omx-slot[data-slot="' + slot + '"]{' + blocks.css.slice(':root{'.length);
    }

    /** Non-default JS params of a slot as JSON text ("{}" when none). */
    function jsParams(P, defs, values) {
        var blocks = P.blocks(defs, values);
        return blocks.jsBlock ? blocks.jsBlock.slice('window.omxParams='.length, -1) : '{}';
    }

    /* ---- per-sample CSS scoping (mirrors omochix_learn_composer_scope_css) ---- */

    /** Index of the "}" that closes the "{" at open, or -1 (sample CSS has no braces inside strings). */
    function matchBrace(text, open) {
        var depth = 0;
        for (var k = open; k < text.length; k++) {
            var c = text.charAt(k);
            if (c === '{') depth++;
            else if (c === '}' && --depth === 0) return k;
        }
        return -1;
    }

    /** Split a selector list at the commas outside () and []. */
    function splitSelectors(list) {
        var parts = [];
        var depth = 0;
        var start = 0;
        for (var k = 0; k < list.length; k++) {
            var c = list.charAt(k);
            if (c === '(' || c === '[') depth++;
            else if (c === ')' || c === ']') depth--;
            else if (c === ',' && depth === 0) { parts.push(list.slice(start, k)); start = k + 1; }
        }
        parts.push(list.slice(start));
        return parts;
    }

    /** One selector under the scope; a leading ":root…" compound (theme, play state) stays in front. */
    function scopeSelector(selector, scope) {
        var m = /^:root((?:\[[^\]]*\]|:[a-z-]+(?:\([^)]*\))?)*)/i.exec(selector);
        if (m) {
            var rest = selector.slice(m[0].length).replace(/^\s+/, '');
            return m[0] + ' ' + scope + (rest ? ' ' + rest : '');
        }
        return scope + ' ' + selector;
    }

    function scopeRules(text, scope, suffix) {
        var out = '';
        var i = 0;
        while (i < text.length) {
            var open = text.indexOf('{', i);
            var close = open === -1 ? -1 : matchBrace(text, open);
            if (close === -1) { out += text.slice(i); break; }
            var prelude = text.slice(i, open);
            var body = text.slice(open + 1, close);
            var lead = /^\s*/.exec(prelude)[0];
            var head = prelude.slice(lead.length);
            if (/^@(media|supports)\b/i.test(head)) {
                out += prelude + '{' + scopeRules(body, scope, suffix) + '}';
            } else if (/^@keyframes\b/i.test(head)) {
                out += lead + head.replace(/^(@keyframes\s+)([A-Za-z0-9_-]+)/i, function (all, at, name) { return at + name + suffix; }) + '{' + body + '}';
            } else if (head.charAt(0) === '@') {
                out += prelude + '{' + body + '}';
            } else {
                var trail = /\s*$/.exec(head)[0];
                var list = head.slice(0, head.length - trail.length);
                out += lead + splitSelectors(list).map(function (part) {
                    var ws = /^\s*/.exec(part)[0];
                    return ws + scopeSelector(part.slice(ws.length), scope);
                }).join(',') + trail + '{' + body + '}';
            }
            i = close + 1;
        }
        return out;
    }

    /**
     * One sample's CSS confined to its wrapper, so samples shown or pasted
     * together never style each other: every selector gets the wrapper in
     * front, and each @keyframes name gets the suffix, also where the
     * sample's animation / animation-name declarations use it.
     */
    function scopeCss(css, scope, suffix) {
        css = String(css || '');
        var names = [];
        css.replace(/@keyframes\s+([A-Za-z0-9_-]+)/g, function (all, name) {
            if (names.indexOf(name) === -1) names.push(name);
            return all;
        });
        var out = scopeRules(css, scope, suffix);
        if (!names.length) return out;
        return out.replace(/(^|[^\w-])(animation(?:-name)?\s*:)([^;}]*)/g, function (all, before, prop, value) {
            return before + prop + value.replace(/[A-Za-z0-9_-]+/g, function (word) {
                return names.indexOf(word) !== -1 ? word + suffix : word;
            });
        });
    }

    /**
     * The syntax scopeCss() does not rewrite faithfully, as sorted codes ([] when none).
     * It never changes scopeCss()'s output: samples are checked against it by the tests
     * (tests/learn-composer), so an unsupported rule fails there instead of being passed
     * through unscoped without a word. Mirrors omochix_learn_composer_scope_issues.
     */
    function scopeIssues(css) {
        css = String(css || '');
        var found = [];
        function add(code) { if (found.indexOf(code) === -1) found.push(code); }
        if (/\/\*/.test(css)) add('comment');
        // Nesting (&) is not rewritten; Unicode spaces are \s in JS but not in PHP's PCRE.
        if (/&/.test(css)) add('nesting');
        var SPACES = /[\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]/g;
        if (SPACES.test(css)) {
            add('unicode-space');
            css = css.replace(SPACES, ' '); // the remaining checks then see the same text as PHP
        }
        // Vendor-prefixed at-rules (@-webkit-keyframes ...) are reported too.
        css.replace(/@(-?[A-Za-z][\w-]*)/g, function (all, name) {
            if (name !== 'media' && name !== 'supports' && name !== 'keyframes') add('at-rule:' + name);
            return all;
        });
        if (/"[^"]*[{}][^"]*"|'[^']*[{}][^']*'/.test(css)) add('brace-in-string');
        if (css.split('{').length !== css.split('}').length) add('unbalanced-braces');
        if (/(^|[{};,>+~\s])(html|body)(?=[\s,{.:\[#>+~]|$)/.test(css)) add('document-selector');
        if (/:root[^\s{,]*\([^)]*\(/.test(css)) add('root-nested-parens');
        var names = [];
        css.replace(/@keyframes\s+([A-Za-z0-9_-]+)/g, function (all, name) { if (names.indexOf(name) === -1) names.push(name); return all; });
        css.replace(/--[\w-]+\s*:[^;}]*/g, function (decl) {
            decl.replace(/[A-Za-z0-9_-]+/g, function (word, offset) {
                if (offset > 0 && names.indexOf(word) !== -1) add('keyframes-via-variable');
                return word;
            });
            return decl;
        });
        return found.sort();
    }

    var SLOT_SHIM = 'function omxSlot(n,p){var l=[];var r=document.querySelector(\'.omx-slot[data-slot="\'+n+\'"]\')||document;return{root:r,reduced:!!window.omx.reduced,animate:function(f){window.omx.animate(f)},param:function(k,d){return Object.prototype.hasOwnProperty.call(p,k)?p[k]:d},onParams:function(f){l.push(f)}}}';
    var FIT_SCRIPT = '(function(){var r=document.documentElement,w=parseInt(r.getAttribute("data-stage-w"),10)||320,h=parseInt(r.getAttribute("data-stage-h"),10)||180;function fit(){var s=document.querySelectorAll(".omx-slot");for(var i=0;i<s.length;i++){var k=s[i].clientWidth/w;s[i].style.height=Math.round(h*k)+"px";var g=s[i].querySelector(".omx-stage");if(g){g.style.setProperty("--omx-w",w+"px");g.style.setProperty("--omx-h",h+"px");g.style.setProperty("--omx-scale",String(k));}}}window.addEventListener("resize",fit);fit();}());';
    var COMBINED_CSS = 'html,body{height:auto;overflow:hidden}.omx-slot{position:relative;width:100%;max-width:640px;margin:0 auto;overflow:hidden}.omx-slot+.omx-slot{border-top:1px solid var(--line)}.omx-slot .omx-stage{transform-origin:top left;left:0;top:0;transform:scale(var(--omx-scale,1))}';

    function escapeHtml(text) {
        return String(text).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;');
    }

    /**
     * One sandboxed document with the slots stacked in order.
     * catalog: {stage, runtime:{css,js}, items}; slots: [{slug, params}] (sanitized composition slots);
     * title: document title.
     */
    function buildCombinedDoc(catalog, P, slots, title) {
        var scoped = [];
        var css = [];
        var html = [];
        var js = [];
        var n = 0;
        slots.forEach(function (slot) {
            var item = catalog.items[slot.slug];
            if (!item) return;
            n++;
            var defs = item.params || [];
            var values = P.sanitize(defs, slot.params || {});
            var block = scopedBlock(P, defs, values, n);
            if (block) scoped.push(block);
            if (item.css) css.push('<style>' + scopeCss(item.css, '.omx-slot[data-slot="' + n + '"]', '-s' + n) + '</style>');
            html.push('<section class="omx-slot" data-slot="' + n + '"><div class="omx-stage">' + (item.html || '') + '</div></section>');
            if (item.js) js.push('<script>(function(omx){' + item.js + '}(omxSlot(' + n + ',' + jsParams(P, defs, values) + ')));</script>');
        });
        return '<!doctype html><html lang="ja" data-theme="light" data-stage-w="' + catalog.stage.width + '" data-stage-h="' + catalog.stage.height + '">'
            + '<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            + '<title>' + escapeHtml(title || '') + '</title>'
            + '<style>' + (catalog.runtime.css || '') + '</style>'
            + '<style>' + COMBINED_CSS + '</style>'
            + '<style id="omx-params">' + scoped.join('') + '</style>'
            + css.join('')
            + '</head><body>' + html.join('')
            + '<script>' + (catalog.runtime.js || '') + '</script>'
            + '<script>' + SLOT_SHIM + '</script>'
            + js.join('')
            + '<script>' + FIT_SCRIPT + '</script>'
            + '</body></html>';
    }

    /* ---- implementation brief (mirrors omochix_learn_composer_brief) ---- */

    function fillTemplate(template, map) {
        return String(template).replace(/\{\{[a-z_]+\}\}/g, function (token) {
            return Object.prototype.hasOwnProperty.call(map, token) ? map[token] : token;
        });
    }

    /** A note as it may appear in Markdown: never a list/heading/quote marker at line start. */
    function briefNote(note) {
        note = sanitizeNote(note);
        return /^[#\-*>|+]/.test(note) ? '　' + note : note;
    }

    function noteLabel(presets, kind, note) {
        return presets && presets[kind] && Object.prototype.hasOwnProperty.call(presets[kind], note) ? presets[kind][note] : note;
    }

    /*
     * Design tokens the sample CSS refers to, with the preview runtime's
     * :root values (assets/css/learn-preview-runtime.css), so the brief's
     * code renders outside the theme. Mirrors omochix_learn_composer_tokens().
     */
    var TOKENS = [
        ['--bg', '#f7f7f5'],
        ['--surface', '#ffffff'],
        ['--text', '#101010'],
        ['--muted', '#666663'],
        ['--line', 'rgba(16, 16, 16, 0.12)'],
        ['--primary', '#6e4bff'],
        ['--blue', '#2563eb'],
        ['--amber', '#d97706']
    ];
    /* The runtime's dark-theme values, quoted in the comment (mirrors omochix_learn_composer_dark_tokens). */
    var DARK_TOKENS = [
        ['--bg', '#171719'],
        ['--surface', '#242329'],
        ['--text', '#f5f5f1'],
        ['--muted', '#a3a39e'],
        ['--line', 'rgba(255, 255, 255, 0.14)'],
        ['--primary', '#9b84ff'],
        ['--blue', '#60a5fa'],
        ['--amber', '#f5a455']
    ];
    /* Byte-identical to omochix_learn_composer_token_comment() (the PHP side does not translate it). */
    var TOKEN_COMMENT = '/* 見本が参照する色（ライト）。ページのテーマの色に置き換える。\n   ダークのときの参考値: ' + DARK_TOKENS.map(function (t) { return t[0] + ':' + t[1]; }).join(';') + ' */';

    /** ".omx-motion-n{--bg:…;…;--amber:…}" (mirrors omochix_learn_composer_token_block). */
    function tokenBlock(n) {
        return '.omx-motion-' + n + '{' + TOKENS.map(function (t) { return t[0] + ':' + t[1]; }).join(';') + '}';
    }

    /** The sample HTML with each JS parameter's data-<key> attribute at the current value (mirrors omochix_learn_composer_brief_html). */
    function briefHtml(P, item, defs, values) {
        var html = item.html || '';
        defs.forEach(function (def) {
            if (def.target !== 'js') return;
            var v = Object.prototype.hasOwnProperty.call(values, def.key) ? values[def.key] : def['default'];
            var text = def.type === 'range' ? P.formatNumber(v) : String(v);
            html = html.replace(new RegExp('\\bdata-' + def.key + '="[^"]*"'), 'data-' + def.key + '="' + text + '"');
        });
        return html;
    }

    /** Whether the sample's HTML carries a data-<key> attribute for a JS parameter (mirrors omochix_learn_composer_html_carries). */
    function htmlCarries(item, key) {
        return new RegExp('\\bdata-' + key + '="[^"]*"').test(item.html || '');
    }

    /**
     * Non-default JS params for the brief's omxSlot() ("{}" when none); keys
     * the HTML carries as data-<key> are left to the attribute (mirrors
     * omochix_learn_composer_brief_js_params).
     */
    function briefJsParams(P, item, defs, values) {
        var blocks = P.blocks(defs, values);
        if (!blocks.jsBlock) return '{}';
        var js = JSON.parse(blocks.jsBlock.slice('window.omxParams='.length, -1));
        Object.keys(js).forEach(function (key) { if (htmlCarries(item, key)) delete js[key]; });
        return Object.keys(js).length ? JSON.stringify(js) : '{}';
    }

    /**
     * The copyable implementation code of one motion, scoped with a wrapper
     * class instead of :root: tokens, non-default parameters, sample CSS,
     * HTML (data-* at the current values) and, for JS samples, the runtime
     * shim + per-slot shim + sample. item: catalog entry {html, css, js,
     * params}; meta: {id, name:{ja,en}, url}; shims: {shim, slotShim}.
     */
    function briefCode(P, item, meta, values, n, shims) {
        var defs = item.params || [];
        values = P.sanitize(defs, values || {});
        var blocks = P.blocks(defs, values);
        var parts = [];
        parts.push('<!-- ' + meta.name.ja + ' (' + meta.name.en + ') | OmochiX Learn 動く見本 #' + meta.id + (meta.url ? ' | ' + meta.url : '') + ' -->');
        var scoped = blocks.css ? '.omx-motion-' + n + '{' + blocks.css.slice(':root{'.length) + '\n' : '';
        parts.push('<style>\n' + TOKEN_COMMENT + '\n' + tokenBlock(n) + '\n' + scoped + scopeCss(item.css, '.omx-motion-' + n, '-m' + n) + '\n</style>');
        parts.push('<div class="omx-motion omx-motion-' + n + '">\n' + briefHtml(P, item, defs, values) + '\n</div>');
        if (item.js) {
            parts.push('<script>\n' + shims.shim + '\n' + shims.slotShim + '\n(function(omx){\n' + item.js + '\n}(omxSlot(' + n + ',' + briefJsParams(P, item, defs, values) + ')));\n</script>');
        }
        return parts.join('\n\n');
    }

    /**
     * The whole brief as Markdown. ctx: {items (catalog), data (per-sample
     * facts), shim, slotShim, templates, assistants, presets, noParams}.
     */
    function buildBrief(ctx, P, composition, assistant) {
        var comp = sanitize(ctx.items, P, composition);
        var t = ctx.templates;
        if (!comp.slots.length) return '';
        if (!ctx.assistants[assistant]) assistant = 'claude-code';
        var list = [];
        var slots = [];
        comp.slots.forEach(function (slot, i) {
            var n = i + 1;
            var item = ctx.items[slot.slug];
            var data = ctx.data[slot.slug];
            var defs = item.params || [];
            var values = P.sanitize(defs, slot.params);
            list.push(fillTemplate(t.list_item, { '{{id}}': data.id, '{{name}}': data.name.ja, '{{en}}': data.name.en, '{{url}}': data.url }));
            var spec = (data.spec || []).map(function (line) { return '  - ' + line; }).join('\n');
            var params = defs.length ? '- ' + P.text(defs, values).replace(/\n- /g, '\n  - ').replace(/\s+$/, '') : '- ' + ctx.noParams;
            slots.push(fillTemplate(t.slot, {
                '{{n}}': String(n),
                '{{name}}': data.name.ja,
                '{{en}}': data.name.en,
                '{{id}}': data.id,
                '{{category}}': data.category,
                '{{url}}': data.url,
                '{{target}}': slot.target ? briefNote(noteLabel(ctx.presets, 'target', slot.target)) : t.note_empty,
                '{{intent}}': slot.intent ? briefNote(noteLabel(ctx.presets, 'intent', slot.intent)) : t.note_empty,
                '{{summary}}': data.summary,
                '{{spec}}': spec,
                '{{params_text}}': params,
                '{{use}}': data.use,
                '{{tech}}': data.tech,
                '{{code}}': briefCode(P, item, { id: data.id, name: data.name, url: data.url }, values, n, { shim: ctx.shim, slotShim: ctx.slotShim })
            }));
        });
        var header = fillTemplate(t.header, {
            '{{assistant_line}}': ctx.assistants[assistant].line,
            '{{count}}': String(comp.slots.length),
            '{{list}}': list.join('\n')
        });
        return header + '\n' + slots.join('\n') + '\n' + t.footer + '\n';
    }

    return {
        VERSION: VERSION,
        MAX_SLOTS: MAX_SLOTS,
        NOTE_MAX: NOTE_MAX,
        sanitize: sanitize,
        sanitizeNote: sanitizeNote,
        rawUrlEncode: rawUrlEncode,
        toHash: toHash,
        parseHash: parseHash,
        isEmpty: isEmpty,
        scopedBlock: scopedBlock,
        scopeCss: scopeCss,
        scopeIssues: scopeIssues,
        jsParams: jsParams,
        buildCombinedDoc: buildCombinedDoc,
        TOKENS: TOKENS,
        DARK_TOKENS: DARK_TOKENS,
        TOKEN_COMMENT: TOKEN_COMMENT,
        tokenBlock: tokenBlock,
        briefHtml: briefHtml,
        briefJsParams: briefJsParams,
        briefNote: briefNote,
        briefCode: briefCode,
        buildBrief: buildBrief
    };
}));
