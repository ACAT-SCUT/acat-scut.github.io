(() => {
  if (!window.HTMLDialogElement) return;
  const dialog = document.createElement('dialog');
  dialog.className = 'study';
  dialog.setAttribute('aria-labelledby','method-name');
  dialog.innerHTML = '<header><strong id="method-name"></strong><button type="button" aria-label="关闭">×</button></header><a target="_blank" rel="noopener" aria-label="在新标签页查看原尺寸示意图"><img alt=""></a><p></p>';
  document.body.append(dialog);
  dialog.querySelector('button').onclick = () => dialog.close();
  dialog.onclick = event => {
    if(event.target === dialog) {
      const r = dialog.getBoundingClientRect();
      if(event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) dialog.close();
    }
  };
  for (const link of document.querySelectorAll('.enlarge')) {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      if (link.closest('.task-example') && matchMedia('(max-width: 760px)').matches) return;
      event.preventDefault();
      const caption = link.parentElement.querySelector('figcaption');
      dialog.querySelector('strong').textContent = link.dataset.caption || (caption.querySelector('a').textContent + ' · 方法示意图');
      dialog.querySelector('a').href = link.href;
      dialog.querySelector('img').src = link.href;
      dialog.querySelector('p').hidden = link.closest('.task-example') !== null;
      dialog.querySelector('p').textContent = link.querySelector('img').alt;
      dialog.showModal();
    });
  }
})();
