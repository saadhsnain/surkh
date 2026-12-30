# Install Surkh

You need a Mac with an Apple chip (M1 or newer) and macOS 15 or later. To check, open the Apple menu  and choose **About This Mac**.

## 1. Download

1. Open the [latest release](https://github.com/saadhsnain/surkh/releases/latest).
2. Under **Assets**, click the file that ends in `.zip`.
3. Open your **Downloads** folder and double-click the zip if it did not open by itself. You get **Surkh**.
4. Drag **Surkh** into your **Applications** folder.

## 2. Open it the first time

macOS blocks Surkh the first time, because it is not yet signed with a paid Apple developer account. You allow it once. The pictures below are from macOS 27; on other versions the words may differ a little.

**Double-click Surkh.** This message appears. Click **Done**. Do not click Move to Trash.

<img src="install/1-blocked.png" width="260" alt="A message saying Surkh was not opened, with the buttons Move to Trash and Done">

**Open System Settings** (Apple menu ), click **Privacy & Security**, and scroll down to **Security**. Next to “Surkh was blocked to protect your Mac”, click **Open Anyway**.

<img src="install/2-open-anyway.png" width="470" alt="The Security section of Privacy & Security, with an Open Anyway button beside the note that Surkh was blocked">

**Click Open Anyway again.** Your Mac then asks for your password or Touch ID.

<img src="install/3-confirm.png" width="260" alt="A message asking whether to open Surkh, with the buttons Move to Trash, Open Anyway and Done">

That is all. From now on, Surkh opens like any other app.

## If something is different

- **There is no Open Anyway button.** Double-click Surkh again, then go back to Privacy & Security. The button stays for about an hour after a try.
- **A work or school Mac does not allow it.** Ask whoever manages the Mac.

Only allow an app when you trust where it came from. Download Surkh from this repository only. Its code is all here, and you can [build it yourself](../README.md#build) instead.

## Updating and removing

To update, quit Surkh, download the new zip and replace the app in Applications. You may need to allow it again. Your notes stay.

To remove it, drag Surkh from Applications to the Trash. Your notes are in `~/Library/Application Support/Surkh`; delete that folder only if you no longer want them.
