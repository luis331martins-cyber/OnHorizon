# OnHorizon
O ecrã principal (launcher) do rádio Android do carro, e a app do iPhone que o configura.
- **Instalar:** https://luis331martins-cyber.github.io/OnHorizon/ (`docs/`): `OnHorizon.apk` no rádio, `OnHorizon.mobileconfig` no iPhone.
- **Conta:** a do Norteo. As definições ficam em `households/RUMO…/files/ondash`, cada uma no seu campo; as imagens em `ondash-foto` e `ondash-logo`; as apps do rádio em `ondash-carro`; o último sítio onde o carro parou em `ondash-lugar` (só o último, e pode desligar-se).
- **Carro:** `assets/index.html` é o ecrã; `src/` trata de música, GPS, volume, apps e meteorologia (Open-Meteo, com a posição arredondada a 1 km). Android 7 ou mais recente.
- **iPhone:** `iphone/`. `iphone.py` cria `docs/` e reaproveita o desenho do carro. O rádio e o iPhone têm a mesma versão: ao mudar ficheiros, subir `versionCode` e `versionName` no manifesto. `docs/versao.json` avisa o rádio e `sw.js` avisa o iPhone.
- **Compilar:** `./build.sh` (Android SDK, variáveis `BT` e `PF`) e depois `python3 iphone.py`. Precisa sempre da mesma chave (`chave.p12`), que nunca vai para o repositório: sem ela, uma versão nova só instala depois de apagar a antiga.
- **Testar:** `node testes/par.js`, com os emuladores do Firebase ligados, `node testes/estilos.js pasta` e `node testes/funcoes.js pasta`.
