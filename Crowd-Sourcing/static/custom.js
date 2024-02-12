window.onload = function() {
    // Favicon
    var link = document.createElement('link');
    link.rel = 'icon';
    link.href = '/static/Table-Tennis-4.ico';
    document.head.appendChild(link);

    // Alert
    alert("This Survey Will End on April 1 20XX! Please Do this Survey Only Once!");

    // Change Footer
    $("footer").html("This is made by Avyukt Yadav");

    // Auto Scroll
    var observer = new MutationObserver(function() {
        window.scrollTo(0, document.body.scrollHeight);
    });
    observer.observe(document.body, {childList: true, subtree: true});
};
