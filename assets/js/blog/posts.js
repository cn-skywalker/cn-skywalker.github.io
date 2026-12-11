/*
 * 博客列表页的筛选脚本（不依赖 jQuery）。
 *
 * 状态只有两个条件：标签（tag，记录在地址栏 hash 中）和搜索词（q，只在本次输入中有效）。
 * 分类按钮是普通链接，脚本不拦截它们；"清除筛选"只清空标签和搜索词，留在当前页。
 * 页面在没有脚本时也是完整可用的：列表、专题系列、分类链接都在 HTML 里。
 */
(function () {
  'use strict';

  var root = document.querySelector('[data-blog]');
  if (!root) return;

  var total = parseInt(root.getAttribute('data-total'), 10) || 0;
  var items = toArray(root.querySelectorAll('.blog-item'));
  var years = toArray(root.querySelectorAll('.blog-year'));
  var series = root.querySelector('.blog-series');
  var status = document.getElementById('blog-status');
  var statusText = status ? status.querySelector('.blog-status__text') : null;
  var empty = document.getElementById('blog-empty');
  var toggle = document.getElementById('blog-tags-toggle');
  var panel = document.getElementById('blog-tags');
  var search = document.getElementById('blog-search');
  var tagLinks = toArray(root.querySelectorAll('.blog-tag[data-tag]'));
  var clearButton = status ? status.querySelector('.blog-clear') : null;

  var state = { tag: '', q: '' };
  var timer = null;

  /* 年份标题里的篇数：初始值记下来，筛选时显示“可见/总数” */
  years.forEach(function (section) {
    var count = section.querySelector('.blog-year__count');
    if (count) count.setAttribute('data-total', count.textContent);
  });

  function toArray(list) {
    return Array.prototype.slice.call(list);
  }

  /* 地址栏记录的是 Liquid url_encode 的结果（空格写成 +），解码时先还原空格 */
  function readTagFromHash() {
    var match = /^#tag=(.+)$/.exec(window.location.hash);
    if (!match) return '';
    try {
      return decodeURIComponent(match[1].replace(/\+/g, ' '));
    } catch (err) {
      return '';
    }
  }

  function encodeTag(tag) {
    return encodeURIComponent(tag).replace(/%20/g, '+');
  }

  /* 修改地址栏而不滚动页面；不支持时退回直接设置 hash */
  function setHash(hash) {
    var target = window.location.pathname + window.location.search + hash;
    if (window.history && window.history.pushState) {
      try {
        window.history.pushState(null, '', target);
        return;
      } catch (err) {
        /* 忽略，改用下面的方式 */
      }
    }
    window.location.hash = hash;
  }

  function postTags(item) {
    var raw = item.getAttribute('data-tags') || '';
    return raw ? raw.split('|') : [];
  }

  function setPanel(open) {
    if (toggle) toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (panel) panel.hidden = !open;
  }

  /* 应用当前状态：隐藏不匹配的文章、空年份、专题系列，并更新状态行 */
  function apply() {
    var tag = state.tag;
    var q = state.q.trim().toLowerCase();
    var filtering = Boolean(tag || q);
    var shown = 0;

    items.forEach(function (item) {
      var visible = true;
      if (tag) visible = postTags(item).indexOf(tag) !== -1;
      if (visible && q) {
        visible = (item.getAttribute('data-search') || '').toLowerCase().indexOf(q) !== -1;
      }
      item.hidden = !visible;
      if (visible) shown += 1;
    });

    years.forEach(function (section) {
      var shownHere = section.querySelectorAll('.blog-item:not([hidden])').length;
      var count = section.querySelector('.blog-year__count');
      section.hidden = shownHere === 0;
      if (count) {
        count.textContent = filtering ? shownHere + ' / ' + count.getAttribute('data-total') : count.getAttribute('data-total');
      }
    });

    if (series) series.hidden = filtering;

    if (status) {
      status.hidden = !filtering;
      if (statusText) statusText.textContent = '显示 ' + shown + ' 篇（共 ' + total + ' 篇）';
    }
    if (empty) empty.hidden = !(filtering && shown === 0);

    tagLinks.forEach(function (link) {
      var active = Boolean(tag) && link.getAttribute('data-tag') === tag;
      if (active) {
        link.classList.add('is-active');
      } else {
        link.classList.remove('is-active');
      }
    });
  }

  function setTag(tag) {
    state.tag = tag;
    if (tag) {
      setHash('#tag=' + encodeTag(tag));
    } else if (window.location.hash) {
      setHash('');
    }
    apply();
  }

  /* 标签胶囊：拦截跳转，用 pushState 记录，保证"后退"能撤销筛选 */
  tagLinks.forEach(function (link) {
    link.addEventListener('click', function (event) {
      event.preventDefault();
      setTag(link.getAttribute('data-tag') || '');
    });
  });

  /* 搜索：不区分大小写的子串匹配，输入后 120ms 防抖 */
  if (search) {
    search.addEventListener('input', function () {
      if (timer) window.clearTimeout(timer);
      timer = window.setTimeout(function () {
        state.q = search.value;
        apply();
      }, 120);
    });
  }

  /* 清除筛选：只清空标签和搜索词，留在当前页 */
  if (clearButton) {
    clearButton.addEventListener('click', function () {
      state.q = '';
      if (search) search.value = '';
      setTag('');
    });
  }

  /* 标签面板的展开与收起 */
  if (toggle) {
    toggle.addEventListener('click', function () {
      setPanel(toggle.getAttribute('aria-expanded') !== 'true');
    });
  }

  window.addEventListener('hashchange', function () {
    state.tag = readTagFromHash();
    /* 从别的入口带着标签回到本页时，把面板展开，让当前标签可见 */
    setPanel(Boolean(state.tag));
    apply();
  });

  /* 初始化：显示"标签"按钮，读取地址栏里的标签 */
  if (toggle) toggle.hidden = false;
  state.tag = readTagFromHash();
  setPanel(Boolean(state.tag));
  apply();
})();
