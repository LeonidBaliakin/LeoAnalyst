/* Language and currency for people come only from the visitor's IP country:
   RU / BY -> Russian + roubles, any other country -> English + dollars.
   There is no manual switch. Runs before each dashboard's app.js.

   Search engines are different: every page has two addresses,
   /page/ (Russian) and /page/en.html (English). Crawlers get the language
   of the address they asked for, so Yandex and Google index each version
   with matching text, title and description. */
(function(){
  var KEY='geoLocale';
  var ORIGIN='https://analyticsbuild.com';
  var englishPage=location.pathname.endsWith('/en.html');
  var PAGE_LANG=englishPage||/[?&]lang=en(&|$)/.test(location.search)?'en':'ru';
  var IS_BOT=/bot|crawl|spider|slurp|yandex|bingpreview|lighthouse|pagespeed|google-inspectiontool|googleother|facebookexternalhit|telegrambot|vkshare/i.test(navigator.userAgent||'');
  window.PAGE_LANG=PAGE_LANG;window.IS_BOT=IS_BOT;

  function get(){try{var v=localStorage.getItem(KEY);return v==='ru'||v==='en'?v:null}catch(e){return null}}
  function browser(){return /^(ru|be)(-|$)/i.test(navigator.language||'')?'ru':'en'}
  function apply(loc){
    var cur=loc==='ru'?'RUB':'USD';
    try{
      localStorage.setItem('pulse_lang',loc);localStorage.setItem('pulse_currency',cur);
      localStorage.setItem('leoFinance_language',JSON.stringify(loc));localStorage.setItem('leoFinance_currency',JSON.stringify(cur));
      localStorage.setItem('mira_lang',JSON.stringify(loc));localStorage.setItem('mira_cur',JSON.stringify(cur));
      localStorage.setItem('ritm_lang',JSON.stringify(loc));
      localStorage.setItem('mag_lang',JSON.stringify(loc));
    }catch(e){}
    document.documentElement.lang=loc;
  }

  /* ---- search tags: canonical, title, description, og:locale ---- */
  var path=location.pathname;
  var canonical=ORIGIN+path+(PAGE_LANG==='en'&&!englishPage?'?lang=en':'');
  function setLink(rel,href){var l=document.querySelector('link[rel="'+rel+'"]:not([hreflang])');if(!l){l=document.createElement('link');l.rel=rel;document.head.appendChild(l)}l.href=href}
  function setMeta(attr,name,val){var m=document.querySelector('meta['+attr+'="'+name+'"]');if(!m){m=document.createElement('meta');m.setAttribute(attr,name);document.head.appendChild(m)}m.setAttribute('content',val)}
  function seoText(){
    var lang=document.documentElement.lang==='en'?'en':'ru';
    setLink('canonical',canonical);
    setMeta('property','og:url',canonical);
    setMeta('property','og:locale',lang==='en'?'en_US':'ru_RU');
    var box=document.getElementById('seo-i18n');if(!box)return;
    var t;try{t=JSON.parse(box.textContent)[lang]}catch(e){return}
    if(!t)return;
    document.title=t.title;
    setMeta('name','description',t.description);
    setMeta('property','og:title',t.title);
    setMeta('property','og:description',t.description);
  }
  window.applySeoText=seoText;

  var used;
  if(IS_BOT||englishPage){used=PAGE_LANG}else{used=get()||browser()}
  apply(used);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',seoText);else seoText();

  // hide every language / currency switch
  var st=document.createElement('style');
  st.textContent='[data-act="lang"],[data-act="cur"],[data-action="lang"],[data-action="currency"],[data-lang],[data-currency]{display:none!important}';
  document.head.appendChild(st);

  /* ---- Yandex Metrica, only after cookie consent (same rule as Google Analytics) ---- */
  var YM_ID=113847848; /* Yandex Metrica counter */
  window.YM_ID=YM_ID;
  try{if(YM_ID&&!IS_BOT&&window.self===window.top&&localStorage.getItem('cookieConsent')==='accepted'){
    (function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();k=e.createElement(t),a=e.getElementsByTagName(t)[0];k.async=1;k.src=r;a.parentNode.insertBefore(k,a)})(window,document,'script','https://mc.yandex.ru/metrika/tag.js','ym');
    ym(YM_ID,'init',{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:true});
  }}catch(e){}

  if(!IS_BOT){(function(){try{var K='leadSrc',q=new URLSearchParams(location.search),u=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'].map(function(k){return q.get(k)}).filter(Boolean),old={};try{old=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
 if(old.t&&Date.now()-old.t>2592e6)old={};var r='';try{if(document.referrer){var h=new URL(document.referrer).host;if(h&&h!==location.host)r=h}}catch(e){}
 if(u.length)old={src:u.join(' / ').slice(0,200),ref:r||old.ref||'',land:location.pathname,t:Date.now()};else if(r&&!old.src&&!old.ref)old={ref:r,land:location.pathname,t:Date.now()};
 if(old.t)localStorage.setItem(K,JSON.stringify(old))}catch(e){}})();}
  if(IS_BOT||englishPage)return;
  // confirm by IP; if the country says otherwise, store it and reload once
  function done(country){
    if(!/^[A-Z]{2}$/.test(country||''))return;
    var loc=(country==='RU'||country==='BY')?'ru':'en';
    try{localStorage.setItem(KEY,loc)}catch(e){}
    if(loc!==used){apply(loc);location.reload()}
  }
  function fetchJSON(url){return fetch(url,{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()})}
  if(!window.fetch)return;
  /* country by IP from our own function in Yandex Cloud (Russia) */
  var API=window.LEADS_API||'https://functions.yandexcloud.net/d4en0qej0cuuk8g2ue4a';
  if(API.indexOf('%%')===0)return;
  fetchJSON(API+'?geo=1').then(function(d){done(d.country_code)}).catch(function(){});
})();
