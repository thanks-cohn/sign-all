chrome.action.onClicked.addListener(() => chrome.tabs.create({url: chrome.runtime.getURL('index.html')}))
// No tab URL, document or identity data. Revoke on activation even where
// Chromium focus emulation hides visibility transitions from the old tab.
chrome.tabs.onActivated.addListener(()=>{
  chrome.runtime.sendMessage({type:'lock-identities'}).catch(()=>{})
})
