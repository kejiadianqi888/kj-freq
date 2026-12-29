(function(){
  // 移动端抽屉
  var burger=document.querySelector('.burger'),drawer=document.querySelector('.drawer');
  if(burger&&drawer){
    burger.addEventListener('click',function(){drawer.classList.add('on');});
    drawer.addEventListener('click',function(e){if(e.target===drawer||e.target.closest('.close'))drawer.classList.remove('on');});
  }
  // 首屏轮播
  var slides=[].slice.call(document.querySelectorAll('.hero .slide')),
      dots=[].slice.call(document.querySelectorAll('.hero .dots i')),idx=0;
  function go(n){slides.forEach(function(s,i){s.classList.toggle('on',i===n);});dots.forEach(function(d,i){d.classList.toggle('on',i===n);});idx=n;}
  if(slides.length>1){
    dots.forEach(function(d,i){d.addEventListener('click',function(){go(i);});});
    setInterval(function(){go((idx+1)%slides.length);},5600);
  }
  // 滚动出现
  // 内容默认可见：不依赖 JS 也能完整阅读，这里只做轻量标记
  [].slice.call(document.querySelectorAll('.reveal')).forEach(function(el){el.classList.add('in');});
  // 回到顶部
  var top=document.querySelector('.cs-top');
  if(top){
    window.addEventListener('scroll',function(){top.classList.toggle('show',window.scrollY>600);});
    top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
  }
  // 功率选型计算器
  var calc=document.getElementById('calc');
  if(calc){
    var kW=document.getElementById('c-kw'),pf=document.getElementById('c-pf'),
        load=document.getElementById('c-load'),out=document.getElementById('c-out'),
        outKva=document.getElementById('c-kva'),outKw=document.getElementById('c-kwout');
    function run(){
      var k=parseFloat(kW.value)||0,p=parseFloat(pf.value)||0.8,f=parseFloat(load.value)||1;
      if(k<=0){outKva.textContent='—';outKw.textContent='请输入负载额定功率';return;}
      var kva=k/p*f, kw=k*f;
      outKva.textContent=kva.toFixed(1)+' kVA';
      outKw.textContent='建议电源容量 '+Math.ceil(kva/5)*5+' kVA（含裕量），对应视在功率 '+kva.toFixed(1)+' kVA';
    }
    [kW,pf,load].forEach(function(el){if(el)el.addEventListener('input',run);});
    run();
  }
  // 表单：记录来源页
  [].slice.call(document.querySelectorAll('form.inquiry')).forEach(function(f){
    var src=f.querySelector('input[name=_source]');
    if(src)src.value=location.href;
  });
})();