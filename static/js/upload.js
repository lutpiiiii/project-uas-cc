document.addEventListener("DOMContentLoaded", function () {
  const fileInput = document.querySelector('input[type="file"]');

  if (!fileInput) return;

  fileInput.addEventListener("change", function () {
    const file = this.files[0];

    if (!file) return;

    const maxSize = 20 * 1024 * 1024;

    if (file.size > maxSize) {
      alert("Ukuran file maksimal 20 MB.");

      this.value = "";
    }
  });
});
