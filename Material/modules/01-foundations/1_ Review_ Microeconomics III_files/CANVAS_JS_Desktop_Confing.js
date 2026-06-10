
/* Table Setup */

window.addEventListener("load", function(){
    let quick_links_tables = document.getElementsByClassName('quick-links-automatic')
    window.quick_links_tables = quick_links_tables
    
    console.info("Script initialized")
    console.info(quick_links_tables)

    for (let quick_links_table of quick_links_tables) {
        let linkParents = quick_links_table.getElementsByTagName('td')

        for (let linkParent of linkParents) {
            linkParent.insertAdjacentHTML('beforeend', '<span class="icon"><span class="arrow">&nbsp;</span></span>');
        }
    }
}, true)

/* Blue Setup */

var BLUE_CANVAS_SETUP = {
    connectorUrl: "https://evaluation.unisg.ch/BlueConnector",
    canvasAPI: "https://learning.unisg.ch",
    domainName: "com.explorance",
    consumerID: "4ka4tx4nLdejNUrQDGL9zA==",
    defaultLanguage: "en-us"
}
  , BlueCanvasJS = document.createElement("script");
BlueCanvasJS.setAttribute("type", "text/javascript");
BlueCanvasJS.setAttribute("src", "https://evaluation.unisg.ch/BlueConnector/Scripts/Canvas/BlueCanvas.min.js");

document.getElementsByTagName("head")[0].appendChild(BlueCanvasJS);




// iFrame with User ID
if (window.location.href.startsWith("https://learning.unisg.ch/courses/23937")) {
    // Create an observer to detect changes in the DOM (e.g., page load or dynamic content loading)
    const observer = new MutationObserver(() => {
        // Look for all elements with the class "iFrame_with_user_id"
        let iframes = document.querySelectorAll('.iFrame_with_user_id');
        // If elements are found, proceed with the core functionality
        if (iframes.length > 0) {
            // Loop through each iframe and update its src
            iframes.forEach(iframe => {
                iframe.src = iframe.getAttribute("data-base-url") + "?user_id=" + encodeURIComponent(ENV.current_user_id);
            });
            observer.disconnect();  // Stop observing once all iframes have been updated
        }
    });
    // Start observing changes to the DOM (including child elements and subtrees)
    observer.observe(document.body, { childList: true, subtree: true });
}