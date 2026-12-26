// The notice on fuw.lol/fum before that copy of MedApp closes (deploy/FUM-CLOSING.md, step 1).
// nginx adds this file to the pages of /fum/ only (`sub_filter` in frontend/nginx.conf), so the
// app's own image stays as it is. It reads nothing of the person's record and sends nothing.
(function () {
	var KEY = 'fum-notice-hidden';
	var m = /^\/fum\/(en|uk|pl)(?:\/|$)/.exec(location.pathname);
	var lang = m ? m[1] : 'pl';
	var T = {
		pl: ['Ta kopia MedApp zostanie zamknięta. MedApp działa dalej na medapp.net.', 'Twoje dane są tylko w tej przeglądarce i same się nie przeniosą.', '1. Zapisz je do pliku', '2. Wczytaj plik na medapp.net', 'Ukryj'],
		en: ['This copy of MedApp will close. MedApp carries on at medapp.net.', 'Your data is only in this browser and will not move by itself.', '1. Save it as a file', '2. Open the file on medapp.net', 'Hide'],
		uk: ['Цю копію MedApp буде закрито. MedApp працює далі на medapp.net.', 'Ваші дані є лише в цьому браузері й самі не перенесуться.', '1. Збережіть їх у файл', '2. Відкрийте файл на medapp.net', 'Сховати']
	}[lang];
	function hidden() { try { return sessionStorage.getItem(KEY) === '1'; } catch (e) { return false; } }
	function el(tag, text, href) {
		var e = document.createElement(tag);
		e.textContent = text;
		if (href) e.href = href;
		return e;
	}
	function show() {
		if (hidden() || document.getElementById('fum-notice')) return;
		var host = document.createElement('aside');
		host.id = 'fum-notice';
		host.lang = lang;
		host.setAttribute('aria-label', 'MedApp');
		// A shadow root: neither the app's styles nor this bar's reach the other.
		var root = host.attachShadow({ mode: 'open' });
		var css = el('style', ':host{display:block;flex:none}div{background:#fff3cd;color:#3a2c00;font:15px/1.45 system-ui,sans-serif;padding:10px 14px;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;border-bottom:2px solid #b58100}p{margin:0;flex:1 1 260px}a{color:#5a3d00;font-weight:600;padding:10px 0}button{font:inherit;color:inherit;background:none;border:1px solid #8a6500;border-radius:6px;min-height:44px;padding:0 14px;cursor:pointer}');
		var bar = document.createElement('div');
		var p = document.createElement('p');
		p.append(el('strong', T[0]), ' ' + T[1]);
		var base = lang === 'pl' ? '' : '/' + lang;
		var out = el('a', T[3], 'https://medapp.net' + (lang === 'en' ? '' : '/' + lang) + '/restore');
		out.target = '_blank';
		out.rel = 'noopener';
		var close = el('button', T[4]);
		close.type = 'button';
		close.onclick = function () { try { sessionStorage.setItem(KEY, '1'); } catch (e) {} host.remove(); };
		bar.append(p, el('a', T[2], '/fum' + base + '/export'), out, close);
		root.append(css, bar);
		document.body.prepend(host);
	}
	// After the app has taken over its markup, so the bar cannot disturb that; or after 10 s without it.
	var t0 = Date.now();
	(function wait() {
		if (document.documentElement.hasAttribute('data-hydrated') || Date.now() - t0 > 10000) show();
		else setTimeout(wait, 200);
	})();
})();
