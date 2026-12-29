// 按 IP / 语言环境自动进入英文站
(function(){
  if(location.pathname!=='/'&&location.pathname!=='/index.html')return;
  if(/[?&](zh|cn)=1/.test(location.search))return;
  if(sessionStorage.getItem('lang-checked'))return;
  sessionStorage.setItem('lang-checked','1');
  var nav=(navigator.language||'').toLowerCase();
  var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');
  if(nav && nav.indexOf('zh')!==0 && tz.indexOf('Shanghai')<0){ location.replace('/en/'); }
})();