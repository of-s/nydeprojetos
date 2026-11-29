# Mockups com foto real

1. Ache fotos gratuitas de objetos em branco no Pexels (tag de papel, ecobag, cartões, papel sobre pedras, quadro na parede, placa). O Unsplash e as buscas do Pexels bloqueiam acesso automático: encontre pela pesquisa na web e baixe `images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?w=1600`.
2. Monte as artes de cada objeto em `artes_para_mockup.html` e renderize com `render_artes.js` (PNG com fundo transparente).
3. Marque os 4 cantos de cada superfície (veja a imagem com grade de coordenadas) e rode `aplicar_logo_em_foto.py`:
   - `ink`: imprime a arte por cima mantendo papel, sombra e textura (multiplicar).
   - `rep`: troca a superfície inteira (cartão azul, pôster) e reaplica a luz da foto.
4. Guarde os links das fotos usadas num `creditos-fotos.txt`.
