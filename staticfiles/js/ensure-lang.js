// Ensure a default language is set on first visit
(function(){
  function getCookie(name){
    const v = document.cookie.match('(^|;)\\s*' + name + '\\s*=\\s*([^;]+)');
    return v ? v.pop() : '';
  }

  function setCookie(name, value, days){
    let expires = '';
    if(days){
      const d = new Date(); d.setTime(d.getTime() + (days*24*60*60*1000));
      expires = '; expires=' + d.toUTCString();
    }
    document.cookie = name + '=' + value + expires + '; path=/';
  }

  try{
    const cookieLang = getCookie('site_lang');
    const storageLang = (function(){ try{ return localStorage.getItem('site_lang') }catch(e){return null} })();
    if(!cookieLang && !storageLang){
      // default to English
      setCookie('site_lang','en', 365);
      try{ localStorage.setItem('site_lang','en') }catch(e){}
    }
  }catch(e){
    // ignore errors
  }

})();
