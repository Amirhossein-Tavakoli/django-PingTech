(function () {
  const box = document.getElementById("reactions");
  if (!box) return;

  const csrf = box.dataset.csrf;
  const authenticated = box.dataset.auth === "1";

  function message(text) {
    if (window.mdui && mdui.snackbar) {
      mdui.snackbar({ message: text });
    } else {
      alert(text);
    }
  }

  function goToLogin(loginUrl) {
    window.location.href = loginUrl + "?next=" + encodeURIComponent(window.location.pathname);
  }

  function update(btn, data) {
    btn.variant = data.active ? "filled" : "outlined";
    btn.querySelector(".icon").textContent = data.active ? btn.dataset.on : btn.dataset.off;
    const count = btn.querySelector(".count");
    if (count) count.textContent = data.count;
  }

  async function toggle(btn) {
    if (!authenticated) {
      goToLogin(box.dataset.login);
      return;
    }
    if (btn.dataset.busy) return;
    btn.dataset.busy = "1";

    try {
      const response = await fetch(btn.dataset.url, {
        method: "POST",
        headers: { "X-CSRFToken": csrf, "X-Requested-With": "XMLHttpRequest" },
        credentials: "same-origin",
      });

      if (response.status === 401) {
        const data = await response.json();
        goToLogin(data.login_url);
        return;
      }
      if (!response.ok) {
        throw new Error("status " + response.status);
      }
      update(btn, await response.json());
    } catch (error) {
      message("خطایی رخ داد. دوباره تلاش کن.");
    } finally {
      delete btn.dataset.busy;
    }
  }

  box.querySelectorAll(".react-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      toggle(btn);
    });
  });
})();