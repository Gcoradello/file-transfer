const input = document.getElementById('file-input');
const btn = document.getElementById('send-btn');
const statusEl = document.getElementById('status');
const fileNameEl = document.getElementById('file-name');
const dropZone = document.getElementById('drop-zone');
const progressWrap = document.getElementById('progress-wrap');
const progressBar = document.getElementById('progress-bar');
const progressLabel = document.getElementById('progress-label');

input.addEventListener('change', () => updateFileLabel(input.files));
dropZone.addEventListener('dragover', e => { e.preventDefault(); dropZone.classList.add('dragover'); });
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
dropZone.addEventListener('drop', e => {
  e.preventDefault();
  dropZone.classList.remove('dragover');
  input.files = e.dataTransfer.files;
  updateFileLabel(e.dataTransfer.files);
});

function updateFileLabel(files) {
  if (!files.length) return;
  fileNameEl.textContent = files.length === 1
    ? files[0].name
    : `${files.length} arquivos selecionados`;
  btn.disabled = false;
  statusEl.style.display = 'none';
}

btn.addEventListener('click', async () => {
  const files = input.files;
  if (!files.length) return;

  btn.disabled = true;
  statusEl.style.display = 'none';
  progressWrap.style.display = 'block';
  progressBar.style.width = '0%';
  progressLabel.textContent = '0%';

  const formData = new FormData();
  for (const f of files) formData.append('files', f);

  try {
    await new Promise((resolve, reject) => {
      const xhr = new XMLHttpRequest();
      xhr.open('POST', '/upload');
      xhr.upload.onprogress = e => {
        if (e.lengthComputable) {
          const pct = Math.round((e.loaded / e.total) * 100);
          progressBar.style.width = pct + '%';
          progressLabel.textContent = pct + '%';
        }
      };
      xhr.onload = () => xhr.status === 200
        ? resolve(JSON.parse(xhr.responseText))
        : reject(new Error(xhr.responseText));
      xhr.onerror = () => reject(new Error('Erro de rede'));
      xhr.send(formData);
    });

    showStatus('success', `${files.length} arquivo(s) enviado(s) com sucesso!`);
    input.value = '';
    fileNameEl.textContent = '';
    btn.disabled = true;
  } catch (err) {
    showStatus('error', 'Erro ao enviar: ' + err.message);
    btn.disabled = false;
  } finally {
    setTimeout(() => { progressWrap.style.display = 'none'; }, 1000);
  }
});

function showStatus(type, msg) {
  statusEl.className = 'status ' + type;
  statusEl.textContent = msg;
  statusEl.style.display = 'block';
}
