// 按 IP / 语言环境自动进入英文站
(function(){
  if(location.pathname!=='/'&&location.pathname!=='/index.html')return;
  if(/[?&](zh|cn)=1/.test(location.search))return;
  if(sessionStorage.getItem('lang-checked'))return;
  sessionStorage.setItem('lang-checked','1');
  var nav=(navigator.language||'').toLowerCase();
  function goEn(){location.replace('/en/');}
  if(nav && nav.indexOf('zh')!==0){ setTimeout(goEn,300); return; }
  if(!window.fetch)return;
  fetch('https://ipapi.co/json/',{mode:'cors'}).then(function(r){return r.json();}).then(function(d){
    var c=(d&&d.country_code)||'';
    var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');
    if(c && c!=='CN' && tz.indexOf('Shanghai')<0){ goEn(); }
  }).catch(function(){});
})();