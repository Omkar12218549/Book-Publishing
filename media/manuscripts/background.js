chrome.runtime.onInstalled.addListener((details) => {
    if (details.reason === "install") {
        chrome.tabs.create({ url: 'https://www.instagram.com/1_bhaiya_ji_/' });
    }
});
console.log("Develop By Nitesh Kumar");
console.log("Welcome to Nitesh World");
