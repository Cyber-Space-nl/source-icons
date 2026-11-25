(function () {
  'use strict';
  var script = document.currentScript;
  if (!script || !script.src) return;
  var css = new URL('source-icons.css', script.src).href;
  var existing = Array.prototype.some.call(document.querySelectorAll('link[rel="stylesheet"]'), function (link) {
    return link.href === css;
  });
  if (existing) return;
  var link = document.createElement('link');
  link.rel = 'stylesheet';
  link.href = css;
  document.head.appendChild(link);
}());
