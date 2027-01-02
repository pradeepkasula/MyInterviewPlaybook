/* "Apply Theme" dropdown: Purple Theme (default) or Legacy Theme. Choice is saved in localStorage ("palette"). */
(function () {
  var root = document.documentElement;
  var THEMES = [["purple", "Purple Theme"], ["legacy", "Legacy Theme"]];
  var saved = "purple";
  try { var s = localStorage.getItem("palette"); if (s === "legacy" || s === "purple") saved = s; } catch (e) {}
  root.setAttribute("data-palette", saved);

  function build() {
    var wrap = document.createElement("div");
    wrap.className = "apply-theme";
    var label = document.createElement("label");
    label.setAttribute("for", "palette");
    label.textContent = "Apply Theme";
    var sel = document.createElement("select");
    sel.id = "palette";
    THEMES.forEach(function (t) {
      var o = document.createElement("option");
      o.value = t[0]; o.textContent = t[1];
      if (t[0] === saved) o.selected = true;
      sel.appendChild(o);
    });
    sel.addEventListener("change", function () {
      root.setAttribute("data-palette", sel.value);
      try { localStorage.setItem("palette", sel.value); } catch (e) {}
    });
    wrap.appendChild(label);
    wrap.appendChild(sel);
    var side = document.getElementById("sidebar");
    var top = document.querySelector(".top");
    if (side) { wrap.classList.add("in-sidebar"); side.insertBefore(wrap, side.firstChild); }
    else if (top) { wrap.classList.add("in-top"); top.appendChild(wrap); }
    else { wrap.classList.add("floating"); document.body.appendChild(wrap); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
  else build();
})();
