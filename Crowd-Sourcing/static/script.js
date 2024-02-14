function navigateToPage(page) {
    // Update the URL and add a new entry to the browser's history stack
    history.pushState({ page: page }, '', '/pywebio/' + page);

    // If the user clicked the "Survey" button, load the PyWebIO application
    if (page === 'survey') {
        setTimeout(function() {
            window.location.href = '/pywebio/survey';
        }, 1000);  // Delay of 1 second
    }
}

