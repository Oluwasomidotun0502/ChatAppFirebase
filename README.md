# BrainWave ChatApp – Firebase Hosting Project   

This project was completed as part of my internship task at **Brainwave Matrix Solutions**.  
The goal was to deploy a simple static web application using **Firebase Hosting**, exploring the full process from project setup to live deployment.  

---

## 🔗 Live Demo  
👉 Hosting URL: https://brainwavechatapp.web.app  

---

## Project Overview  

This project demonstrates:  
- Creating and structuring a project folder  
- Adding a static HTML file (`index.html`)  
- Installing & configuring Firebase CLI  
- Setting up Firestore Database and Authentication  
- Deploying the app to **Firebase Hosting**  

Each step is documented below with **commands, code snippets, and screenshots**.  

---

## Step 1 – Create Project Folder  


```
mkdir ChatAppFirebase
cd ChatAppFirebase
```

![01-create-project-folder-cmd.png](images/01-create-project-folder-cmd.png)


## Step 2 – Create Index.html File

```
<!DOCTYPE html>
<html>
  <head>
    <title>BrainWave ChatApp</title>
  </head>
  <body>
    <h1>Hello BrainWave ChatApp!</h1>
  </body>
</html>
```

![02-create-index-html.png](images/02-create-index-html.png)


## Step 3 – Organize Folders

I created a src folder and other directories to organize project files.

![03-create-src-and-folders-cmd.png](images/03-create-src-and-folders-cmd.png)


## Step 4 – Setup Firebase Console

Created a new Firebase project from the console.

![04-firebase-console-new-project.png](images/04-firebase-console-new-project.png)


## Step 5 – Add Web App & Copy Config

Registered a new web app and copied the Firebase SDK config.

![05-add-web-app-and-copy-config.png](images/05-add-web-app-and-copy-config.png)


## Step 6 – Basic Index Page

Updated index.html with Firebase integration.

![06-index-page.png](images/06-index-page.png)


## Step 7 – Setup Firestore Database

Enabled Firestore database.

![07-firestore-database-setup.png](images/07-firestore-database-setup.png)


## Step 8 – Firestore Rules Setup

Configured Firestore rules for testing.

![08-firestore-database-setup.png](images/08-firestore-database-setup.png)


## Step 9 – Create Messages Collection

Added a messages collection for chat messages.

![09-create-messages-collection.png](images/09-create-messages-collection.png)


## Step 10 – Test Message Collection

Verified data was stored properly in Firestore.

![10-message-collection-testpage.png](images/10-message-collection-testpage.png)


## Step 11 – Enable Authentication

Enabled Email/Password Authentication in Firebase.

![11-enable-email-password-auth.png](images/11-enable-email-password-auth.png)


## Step 12 – Test Signup & Login

Tested user signup with email/password.

![12-signup-login-test.png](images/12-signup-login-test.png)


## Step 13 – Confirmed Login

Verified successful login in Firebase.

![13-signup-login-confirmed.png](images/13-signup-login-confirmed.png)


## Step 14 – Signup Confirmation

Firebase confirmed new user signup.

![14-signup-firebase-confirmed.png](images/14-signup-firebase-confirmed.png)


## Step 15 – Check Node & NPM

Confirmed Node.js and npm installation.

```
node -v
npm -v
```

![15-check-node-npm.png](images/15-check-node-npm.png)


## Step 16 – Install Firebase Tools

Installed Firebase CLI and logged in:

```
npm install -g firebase-tools
firebase login
```

![16-install-firebase-tools-and-login.png](images/16-install-firebase-tools-and-login.png)


## Step 17 – Initialize Hosting & Deploy

```
firebase init hosting
firebase deploy
```

![17-firebase-init-hosting-and-deploy-success.png](images/17-firebase-init-hosting-and-deploy-success.png)


## Step 18 – Live Site Login

Tested live site login functionality.

![18-live-site-login.png](images/18-live-site-login.png)


## Step 19 – Live Site Running

Verified the site is up and running on Firebase Hosting.

![19-live-site-screenshot.png](images/19-live-site-screenshot.png)


## Step 20 – Firebase Confirmed

Deployment confirmed in Firebase console.

![20-Firebase-confirmed.png](images/20-Firebase-confirmed.png)


## Conclusion

This project demonstrates my ability to:

Set up and structure a project properly

Work with Firebase Hosting, Firestore, and Authentication

Deploy a live static site with working login

It reflects my growth during the internship and my ability to deliver real-world cloud-based solutions.

import { getFirestore, collection, addDoc } from "firebase/firestore";

const db = getFirestore();

async function sendMessage(user, message) {
  try {
    const docRef = await addDoc(collection(db, "messages"), {
      username: user,
      text: message,
      timestamp: new Date()
    });
    console.log("Message sent with ID:", docRef.id);
  } catch (e) {
    console.error("Error adding message:", e);
  }
}

sendMessage("Oluwasomidotun", "Hello BrainWave!");

