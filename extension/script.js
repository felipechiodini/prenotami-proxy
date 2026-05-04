console.log("Rodando o script...");

document.querySelector('#div-container > div:nth-child(9) > div.row > div.col-md-2 > input[type=hidden]:nth-child(2)').value = 'true'

document.addEventListener('click', async () => {
  const texto = await navigator.clipboard.readText();

  const input = document.querySelector('#otp-input');
  if (input) input.value = texto;

}, { once: true });