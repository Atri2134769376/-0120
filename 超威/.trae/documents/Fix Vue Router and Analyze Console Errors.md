I have analyzed the errors and the codebase.

1. **Vue Router Warnings & Blank Page:**

   * **Cause:** The routes `alarm-list` and `alarm-settings` were missing from the Vue Router configuration in `frontend/src/router/index.js`, even though they were linked in `Layout.vue`.

   * **Fix:** I added the missing routes to `frontend/src/router/index.js` mapping them to `AlarmList` and `AlarmSettings` components respectively.

2. **`share-modal.js`** **Error:**

   * **Analysis:** I searched the entire codebase for `share-modal.js` and the string "share-modal" but found no matches.

   * **Conclusion:** This error is likely caused by a browser extension (e.g., a social sharing tool or ad blocker) injecting a script into the page. The error `Cannot read properties of null (reading 'addEventListener')` typically happens when such a script tries to attach an event to an element that isn't on the current page.

3. **`device-management`** **Runtime Error:**

   * **Analysis:** The error `Unchecked runtime.lastError: Could not establish connection. Receiving end does not exist.` is a standard Chrome extension error message, occurring when an extension's background script fails to communicate with the content script.

   * **Conclusion:** This is also unrelated to your application code and is a browser environment issue.

**Summary of Changes:**

* Modified `frontend/src/router/index.js` to include:

  ```javascript
  { path: 'alarm-list', component: AlarmList },
  { path: 'alarm-settings', component: AlarmSettings },
  ```

  This will resolve the blank page issue when clicking "告警列表" (Alarm List) and "告警设置" (Alarm Settings).

