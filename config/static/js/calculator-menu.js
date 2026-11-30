/* Native details handles Enter/Space and remains usable without JavaScript. */
(() => {
    'use strict';
    const menus = () => [...document.querySelectorAll('details.calc-nav')];
    function closeOthers(keep) {
        menus().forEach(menu => { if (menu !== keep) menu.open = false; });
    }
    document.addEventListener('toggle', event => {
        if (event.target.matches?.('details.calc-nav') && event.target.open) closeOthers(event.target);
    }, true);
    document.addEventListener('click', event => {
        const menu = event.target.closest?.('details.calc-nav');
        closeOthers(menu);
        if (menu && event.target.closest('a')) menu.open = false;
    });
    document.addEventListener('keydown', event => {
        if (event.key !== 'Escape') return;
        const menu = menus().find(item => item.open);
        if (menu) { menu.open = false; menu.querySelector('summary').focus(); }
    });
    document.addEventListener('focusin', event => closeOthers(event.target.closest?.('details.calc-nav')));
    window.addEventListener('resize', () => closeOthers(null));
})();
