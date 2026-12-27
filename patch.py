import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
s = re.sub(r'<title>.*?</title>', '<title>OfficialCre8kay — CKM | Chinemerem Kingsley Maduakor</title>', s, count=1, flags=re.S)
inject = '''
<section id="reviews" style="background:#0b0b0f;color:#fff;padding:88px 24px;font-family:Inter,system-ui,sans-serif">
<div style="max-width:920px;margin:0 auto">
<p style="color:#e11d2e;font-weight:700;letter-spacing:.18em;text-transform:uppercase;font-size:13px">OfficialCre8kay — CKM</p>
<h2 style="font-size:44px;line-height:1.1;margin:12px 0 28px">Reviews</h2>
<blockquote style="margin:0;background:#15151d;border:1px solid #2a2a35;border-left:5px solid #e11d2e;border-radius:18px;padding:32px;font-size:21px;line-height:1.65">I started with zero knowledge and confidence in social media, technology, and even AI. Today, I'm amazed at how much I've grown! All thanks to my resilient coach, Kingsley, for his patience, dedication, and willingness to hold my hands through the learning process. From knowing almost nothing to confidently developing mid-level tech skills, building brands online, creating engaging AI-generated video ads, and discovering exciting ways to make money online while having fun! This journey has been an eye-opener, and I'm only getting started. Thank you, Coach Kingsley, for believing in the process and helping me discover what I can do! — Mrs Francis Omowunmi</blockquote>
<blockquote style="margin:24px 0 0;background:#15151d;border:1px solid #2a2a35;border-left:5px solid #e11d2e;border-radius:18px;padding:32px;font-size:21px;line-height:1.65">I've attended Chinemerem Kingsley's class, and it was truly impactful and worth my time. I'm glad I joined, and I'd recommend it to anyone who wants to learn from him. Thank you, and keep up the good work! — Emmanuel Atiba, CEO Limelight Innovative Solutions Ltd.</blockquote>
<blockquote style="margin:24px 0 0;background:#15151d;border:1px solid #2a2a35;border-left:5px solid #e11d2e;border-radius:18px;padding:32px;font-size:21px;line-height:1.65">Attending Chinemerem Kingsley's class was truly an enriching and worthwhile experience. The knowledge, insights, and value I gained made every moment worthwhile. I'm genuinely glad I took the opportunity to be part of the class. I highly recommend his teachings to anyone eager to learn, grow, and gain valuable knowledge. Keep inspiring, keep impacting lives, and keep up the excellent work! Thank you, Chinemerem Kingsley. — Nzube Maduakor, CEO, Cl-stiches</blockquote></div></section>
<script>
(function(){
var pairs=[['Founder of 7Pictures Tech Academy','OfficialCre8kay — CKM'],['Founder & CEO of 7Pictures Tech Academy','OfficialCre8kay — CKM'],['Founder and CEO of 7Pictures Tech Academy','OfficialCre8kay — CKM'],['7Pictures Tech Academy','OfficialCre8kay — CKM Training'],['7Pictures','OfficialCre8kay — CKM'],['\u00a9 2026 Chinemerem Kingsley Maduakor','\u00a9 2026 OfficialCre8kay — CKM, Chinemerem Kingsley Maduakor']];
function apply(){
document.title='OfficialCre8kay — CKM | Chinemerem Kingsley Maduakor';
var sec=document.getElementById('reviews'), foot=document.querySelector('footer');
if(sec&&foot&&sec.nextElementSibling!==foot){foot.parentNode.insertBefore(sec,foot);}
var nav=document.querySelector('header nav, nav');
if(nav&&!nav.querySelector('a[href="#reviews"]')){var a=document.createElement('a');a.href='#reviews';a.textContent='Reviews';a.style.cssText='margin-left:18px;font-weight:600';nav.appendChild(a);}
var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
while(n=w.nextNode()){
if(sec&&sec.contains(n)) continue;
var t=n.nodeValue,o=t;
pairs.forEach(function(pr){t=t.split(pr[0]).join(pr[1]);});
if(t.indexOf('Lagos & Owerri, Nigeria')>-1&&t.indexOf('OfficialCre8kay — CKM \u00b7 Lagos')<0){t=t.replace('Lagos & Owerri, Nigeria','OfficialCre8kay — CKM \u00b7 Lagos & Owerri, Nigeria');}
t=t.replace(/(?<![A-Za-z0-9@])cre8kay(?![A-Za-z0-9])/g,'OfficialCre8kay');
if(t!==o)n.nodeValue=t;
}
}
var i=0,timer=setInterval(function(){apply();if(++i>24)clearInterval(timer);},500);
window.addEventListener('load',apply);
})();
</script>
'''
if 'id="reviews"' not in s:
    s = s.replace('</body>', inject + '</body>', 1)
open(p,'w', encoding='utf-8').write(s)
print('Patched', p)


# Auto-moving reviews slider (one review per slide)
slider = '''<script id="reviews-auto-slide">
(function(){
function init(){
var sec=document.getElementById('reviews');
if(!sec||sec.dataset.sliderReady)return;
var slides=Array.prototype.slice.call(sec.querySelectorAll('blockquote'));
if(slides.length<2)return;
sec.dataset.sliderReady='1';
var view=document.createElement('div');
view.setAttribute('aria-roledescription','carousel');
view.setAttribute('aria-label','Reviews');
view.style.cssText='overflow:hidden;border-radius:18px';
var track=document.createElement('div');
track.style.cssText='display:flex;transition:transform .65s ease;will-change:transform';
slides[0].parentNode.insertBefore(view,slides[0]);
view.appendChild(track);
slides.forEach(function(slide,i){
slide.style.cssText+=';flex:0 0 100%;margin:0;box-sizing:border-box';
slide.setAttribute('aria-label','Review '+(i+1)+' of '+slides.length);
track.appendChild(slide);
});
var controls=document.createElement('div');
controls.style.cssText='display:flex;align-items:center;justify-content:center;gap:14px;margin-top:20px';
var prev=document.createElement('button'),next=document.createElement('button'),dots=document.createElement('div');
prev.textContent='\u2039';next.textContent='\u203a';
prev.setAttribute('aria-label','Previous review');next.setAttribute('aria-label','Next review');
[prev,next].forEach(function(b){b.type='button';b.style.cssText='width:42px;height:42px;border-radius:999px;border:1px solid #2a2a35;background:#15151d;color:#fff;font-size:26px;cursor:pointer;line-height:1';});
dots.style.cssText='display:flex;gap:8px';
var dotButtons=slides.map(function(_,i){
var d=document.createElement('button');d.type='button';
d.setAttribute('aria-label','Go to review '+(i+1));
d.style.cssText='width:10px;height:10px;padding:0;border-radius:999px;border:0;background:#555;cursor:pointer';
d.addEventListener('click',function(){go(i);restart();});
dots.appendChild(d);return d;
});
controls.appendChild(prev);controls.appendChild(dots);controls.appendChild(next);
view.parentNode.insertBefore(controls,view.nextSibling);
var index=0,timer=null;
function go(i){
index=(i+slides.length)%slides.length;
track.style.transform='translateX(-'+(index*100)+'%)';
dotButtons.forEach(function(d,j){d.style.background=j===index?'#e11d2e':'#555';d.setAttribute('aria-current',j===index?'true':'false');});
}
function stop(){if(timer){clearInterval(timer);timer=null;}}
function start(){
stop();
if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
timer=setInterval(function(){go(index+1);},4000);
}
function restart(){start();}
prev.addEventListener('click',function(){go(index-1);restart();});
next.addEventListener('click',function(){go(index+1);restart();});
sec.addEventListener('mouseenter',stop);
sec.addEventListener('mouseleave',start);
sec.addEventListener('focusin',stop);
sec.addEventListener('focusout',start);
var touchX=null;
view.addEventListener('touchstart',function(e){touchX=e.touches[0].clientX;stop();},{passive:true});
view.addEventListener('touchend',function(e){
if(touchX!==null){var dx=e.changedTouches[0].clientX-touchX;if(Math.abs(dx)>40)go(index+(dx<0?1:-1));touchX=null;}
start();
},{passive:true});
go(0);start();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
var tries=0,wait=setInterval(function(){init();if(++tries>24||document.querySelector('#reviews[data-slider-ready]'))clearInterval(wait);},500);
})();
</script>'''
s = open(p, encoding='utf-8').read()
if 'reviews-auto-slide' not in s:
    s = s.replace('</body>', slider + '</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('Added auto-moving reviews slider to', p)
