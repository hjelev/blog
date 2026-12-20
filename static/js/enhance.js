(function () {
  var article = document.querySelector('.post.prose');

  /* ---- Copy buttons on code blocks ------------------------------------- */
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }

  document.querySelectorAll('.prose pre').forEach(function (pre) {
    // Rouge nests <pre> inside .highlight; only decorate the outermost wrapper once.
    if (pre.parentElement.closest('.codeblock')) return;

    var wrap = document.createElement('div');
    wrap.className = 'codeblock';
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'codeblock__copy';
    btn.textContent = 'Copy';
    btn.setAttribute('aria-label', 'Copy code to clipboard');
    wrap.appendChild(btn);

    btn.addEventListener('click', function () {
      var code = pre.querySelector('code') || pre;
      copyText(code.innerText.replace(/\n$/, '')).then(function () {
        btn.textContent = 'Copied';
        btn.classList.add('is-done');
      }, function () {
        btn.textContent = 'Copy failed';
      }).then(function () {
        setTimeout(function () {
          btn.textContent = 'Copy';
          btn.classList.remove('is-done');
        }, 1600);
      });
    });
  });

  /* ---- Steam trailers: an image with data-trailer="<hls url>" -----------
     The image stays as the poster; nothing is fetched from Steam until the
     reader clicks play. Safari plays HLS natively, other browsers get the
     self-hosted hls.js, loaded once on first click. */
  var hlsLoading;
  function loadHls() {
    if (!hlsLoading) {
      hlsLoading = new Promise(function (resolve, reject) {
        var s = document.createElement('script');
        s.src = '/static/js/vendor/hls.light.min.js';
        s.onload = function () { resolve(window.Hls); };
        s.onerror = reject;
        document.head.appendChild(s);
      });
    }
    return hlsLoading;
  }

  document.querySelectorAll('.prose img[data-trailer]').forEach(function (img) {
    var url = img.getAttribute('data-trailer');
    var name = (img.alt || '').split(':')[0];

    var wrap = document.createElement('span');
    wrap.className = 'trailer';
    img.parentNode.insertBefore(wrap, img);
    wrap.appendChild(img);

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'trailer__play';
    btn.setAttribute('aria-label', 'Play the ' + name + ' trailer');
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><span>Trailer</span>';
    wrap.appendChild(btn);

    btn.addEventListener('click', function () {
      var video = document.createElement('video');
      video.controls = true;
      video.playsInline = true;
      video.poster = img.currentSrc || img.src;
      video.width = img.width;
      video.height = img.height;
      video.setAttribute('aria-label', name + ' trailer');
      wrap.classList.add('is-playing');
      wrap.replaceChild(video, img);
      wrap.removeChild(btn);

      if (video.canPlayType('application/vnd.apple.mpegurl')) {
        video.src = url;
        video.play().catch(function () {});
        return;
      }
      loadHls().then(function (Hls) {
        if (!Hls || !Hls.isSupported()) throw new Error('no hls');
        var hls = new Hls({ capLevelToPlayerSize: true });
        hls.loadSource(url);
        hls.attachMedia(video);
        hls.on(Hls.Events.MANIFEST_PARSED, function () { video.play().catch(function () {}); });
      }).catch(function () {
        var p = document.createElement('span');
        p.className = 'trailer__error';
        p.textContent = 'The trailer could not be played here. It is on the game\u2019s Steam page.';
        wrap.appendChild(p);
      });
    });
  });

  /* ---- "On this page" table of contents (wide screens only) ------------ */
  if (!article) return;
  var headings = Array.prototype.slice.call(article.querySelectorAll('h2, h3'));
  if (headings.length < 3) return;

  var used = {};
  function slugify(text) {
    var base = text.toLowerCase().trim().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-') || 'section';
    var slug = base, n = 2;
    while (used[slug] || document.getElementById(slug)) slug = base + '-' + n++;
    used[slug] = true;
    return slug;
  }

  var toc = document.createElement('nav');
  toc.className = 'toc';
  toc.setAttribute('aria-label', 'On this page');
  var inner = document.createElement('div');
  inner.className = 'toc__inner';
  inner.innerHTML = '<div class="toc__title">On this page</div>';
  var list = document.createElement('ol');
  list.className = 'toc__list';

  var links = {};
  headings.forEach(function (h) {
    if (!h.id) h.id = slugify(h.textContent);
    var li = document.createElement('li');
    li.className = 'toc__item toc__item--' + h.tagName.toLowerCase();
    var a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = h.textContent;
    li.appendChild(a);
    list.appendChild(li);
    links[h.id] = a;
  });

  inner.appendChild(list);
  toc.appendChild(inner);
  var content = document.getElementById('content');
  content.appendChild(toc);
  content.classList.add('has-toc');

  // Highlight the section currently being read.
  if ('IntersectionObserver' in window) {
    var current;
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        if (current) current.classList.remove('is-active');
        current = links[entry.target.id];
        if (current) current.classList.add('is-active');
      });
    }, { rootMargin: '0px 0px -70% 0px' });
    headings.forEach(function (h) { observer.observe(h); });
  }
})();
