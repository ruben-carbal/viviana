from pathlib import Path

html = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#fff7f4">
<title>Para Viviana ♡</title>
<style>
</style>
</head>
<body>
<button class="edit-toggle" onclick="openEditor()">✎ Editar página</button>

<header class="hero">
  <div class="cover">
    <div class="flower">✿ &nbsp; ♡ &nbsp; ✿</div>
    <div class="eyebrow" id="dateText">UN PEQUEÑO DETALLE PARA TI</div>
    <h1 id="mainTitle">Para mi Viviana</h1>
    <p class="subtitle" id="subtitle">Dos meses, miles de razones para seguir eligiéndote.</p>
    <button class="primary" onclick="document.getElementById('historia').scrollIntoView({behavior:'smooth'})">Abrir mi sorpresa ♡</button>
    <div class="flower" style="margin-top:28px">❀</div>
  </div>
</header>

<section class="story" id="historia">
 <div class="inner">
  <div class="section-kicker">Un poquito de nosotros</div>
  <h2 id="storyTitle">Nuestra pequeña historia</h2>
  <p class="intro" id="storyIntro">Cada momento tiene algo que lo hace especial. Aquí guardo algunos pedacitos de nuestra historia.</p>
  <div class="gallery">
   <div class="photo-card"><img id="photo1" src="https://placehold.co/600x750/f3e2df/9b6b72?text=Nuestra+foto+1" alt="Nuestra foto 1"><p id="caption1">Un recuerdo bonito</p><label class="upload">Cambiar foto 1<input type="file" accept="image/*" onchange="previewPhoto(event,1)"></label></div>
   <div class="photo-card"><img id="photo2" src="https://placehold.co/600x750/f3e2df/9b6b72?text=Nuestra+foto+2" alt="Nuestra foto 2"><p id="caption2">De esos momentos que guardo</p><label class="upload">Cambiar foto 2<input type="file" accept="image/*" onchange="previewPhoto(event,2)"></label></div>
   <div class="photo-card"><img id="photo3" src="https://placehold.co/600x750/f3e2df/9b6b72?text=Nuestra+foto+3" alt="Nuestra foto 3"><p id="caption3">Y los que faltan por vivir</p><label class="upload">Cambiar foto 3<input type="file" accept="image/*" onchange="previewPhoto(event,3)"></label></div>
  </div>
 </div>
</section>

<section class="reasons">
 <div class="inner">
  <div class="section-kicker">Pequeñas grandes cosas</div>
  <h2 id="reasonsTitle">Algunas razones</h2>
  <p class="intro" id="reasonsIntro">No caben todas aquí, pero estas son unas cuantas.</p>
  <div class="reason-grid">
   <div class="reason" id="reason1">Lorem ipsum dolor sit amet, consectetur adipiscing elit.</div>
   <div class="reason" id="reason2">Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.</div>
   <div class="reason" id="reason3">Ut enim ad minim veniam, quis nostrud exercitation ullamco.</div>
  </div>
 </div>
</section>

<section>
 <div class="inner">
  <div class="section-kicker">Unas palabras para ti</div>
  <h2 id="letterTitle">Una carta para mi niña</h2>
  <div class="letter-wrap">
   <div class="letter" id="letterText">Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer posuere erat a ante venenatis dapibus posuere velit aliquet.

Curabitur blandit tempus porttitor. Aenean lacinia bibendum nulla sed consectetur. Maecenas faucibus mollis interdum.

Con mucho cariño,</div>
   <div class="signature" id="signature">Siempre tuyo ♡</div>
  </div>
 </div>
</section>

<section class="final">
 <div class="inner">
  <div class="flower">♡</div>
  <h2 id="finalTitle">Y esto apenas comienza...</h2>
  <p id="finalText">Gracias por estos dos meses, por tu compañía y por cada sonrisa. Ojalá sigamos sumando recuerdos bonitos.</p>
  <div class="flower">✿</div>
 </div>
</section>
<footer>Hecho con cariño, especialmente para ti. ♡</footer>

<div class="edit-panel" id="editor">
 <div class="panel">
  <h3>Personaliza tu regalo ♡</h3>
  <p>Modifica los textos aquí. Los cambios se guardan en este navegador. Para las fotos, usa los botones debajo de cada imagen.</p>
  <label class="field"><span>Texto pequeño de portada</span><input id="e-dateText"></label>
  <label class="field"><span>Título principal</span><input id="e-mainTitle"></label>
  <label class="field"><span>Frase de portada</span><textarea id="e-subtitle"></textarea></label>
  <label class="field"><span>Título de nuestra historia</span><input id="e-storyTitle"></label>
  <label class="field"><span>Introducción de la galería</span><textarea id="e-storyIntro"></textarea></label>
  <label class="field"><span>Pie de foto 1</span><input id="e-caption1"></label>
  <label class="field"><span>Pie de foto 2</span><input id="e-caption2"></label>
  <label class="field"><span>Pie de foto 3</span><input id="e-caption3"></label>
  <label class="field"><span>Título de las razones</span><input id="e-reasonsTitle"></label>
  <label class="field"><span>Introducción de las razones</span><textarea id="e-reasonsIntro"></textarea></label>
  <label class="field"><span>Razón 1</span><textarea id="e-reason1"></textarea></label>
  <label class="field"><span>Razón 2</span><textarea id="e-reason2"></textarea></label>
  <label class="field"><span>Razón 3</span><textarea id="e-reason3"></textarea></label>
  <label class="field"><span>Título de la carta</span><input id="e-letterTitle"></label>
  <label class="field"><span>Tu carta</span><textarea id="e-letterText" style="min-height:180px"></textarea></label>
  <label class="field"><span>Firma</span><input id="e-signature"></label>
  <label class="field"><span>Título final</span><input id="e-finalTitle"></label>
  <label class="field"><span>Mensaje final</span><textarea id="e-finalText"></textarea></label>
  <div class="actions"><button class="primary" onclick="saveEdits()">Guardar cambios</button><button class="secondary" onclick="closeEditor()">Cerrar</button><button class="secondary" onclick="resetEdits()">Restaurar textos</button></div>
  <p>Consejo: guarda una copia del archivo cuando termines. Las fotos elegidas se guardan en este navegador, no se incrustan automáticamente en el archivo.</p>
 </div>
</div>
<script>
const fields=['dateText','mainTitle','subtitle','storyTitle','storyIntro','caption1','caption2','caption3','reasonsTitle','reasonsIntro','reason1','reason2','reason3','letterTitle','letterText','signature','finalTitle','finalText'];
const defaults={};
fields.forEach(k=>defaults[k]=document.getElementById(k).innerText);
function openEditor(){fields.forEach(k=>document.getElementById('e-'+k).value=document.getElementById(k).innerText);document.getElementById('editor').classList.add('open')}
function closeEditor(){document.getElementById('editor').classList.remove('open')}
function saveEdits(){fields.forEach(k=>{const v=document.getElementById('e-'+k).value;document.getElementById(k).innerText=v;try{localStorage.setItem('viviana-'+k,v)}catch(e){}});closeEditor()}
function resetEdits(){if(!confirm('¿Restaurar los textos originales?'))return;fields.forEach(k=>{document.getElementById(k).innerText=defaults[k];try{localStorage.removeItem('viviana-'+k)}catch(e){}});openEditor()}
function previewPhoto(event,n){const file=event.target.files[0];if(!file)return;const reader=new FileReader();reader.onload=()=>{document.getElementById('photo'+n).src=reader.result;try{localStorage.setItem('viviana-photo'+n,reader.result)}catch(e){alert('La foto es demasiado grande para guardarse en el navegador. Prueba con una versión más pequeña.')}};reader.readAsDataURL(file)}
fields.forEach(k=>{try{const v=localStorage.getItem('viviana-'+k);if(v!==null)document.getElementById(k).innerText=v}catch(e){}});
[1,2,3].forEach(n=>{try{const v=localStorage.getItem('viviana-photo'+n);if(v)document.getElementById('photo'+n).src=v}catch(e){}});
</script>
</body>
</html>'''
path = Path("index.html")
path.write_text(html, encoding="utf-8")
print(f"Creado: {path} ({path.stat().st_size} bytes)")

