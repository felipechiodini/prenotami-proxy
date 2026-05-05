# prenotami-proxy

1. subir proxy `mitmweb -s mock_jquery.py`
3. abrir chrome atras do proxy `google-chrome --proxy-server="127.0.0.1:8080"`
4. acessar area de calendario para cachear requisições (10 minutos antes)
5. requisitar otp code (30 segundos antes)
6. fazer a requisição de inserção
7. se der booking failed, colar isso no console do navegador `document.querySelector('#btnPrenotaNoOtp').click()` (vai tentar novamente)
