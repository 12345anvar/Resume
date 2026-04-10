// Attach click handlers to language links to reliably set language and reload
(function(){
  function handleClick(e){
    const a = e.currentTarget;
    e.preventDefault();
    const href = a.getAttribute('href');
    if(!href) return;
    // try to call the /en/ or /ru/ endpoint, then reload page
    fetch(href, { method: 'GET', credentials: 'same-origin', redirect: 'follow' })
      .then(resp => {
        // if the response redirected, browser followed it; just reload current page
        window.location.reload();
      })
      .catch(err => {
        console.error('Language switch failed', err);
        // fallback: set cookie/localStorage and reload
        try{ document.cookie = 'site_lang=' + (href.indexOf('/ru/')!==-1? 'ru':'en') + '; path=/'; }catch(e){}
        try{ localStorage.setItem('site_lang', (href.indexOf('/ru/')!==-1? 'ru':'en')); }catch(e){}
        window.location.reload();
      });
  }

  document.addEventListener('DOMContentLoaded', ()=>{
    document.querySelectorAll('a.lang-link').forEach(a=>{
      a.removeEventListener('click', handleClick);
      a.addEventListener('click', handleClick);
    });
  });

})();
