# Registration.

This project is a simple **Streamlit web app** that allows users to **register** with a username and password.
It demonstrates the use of **Streamlit forms**, **session state**, and basic user data handling.

## 🚀 Features

* 🧍 Register new users with a username and password
* 🔐 Prevents duplicate usernames
* 💾 Stores user data temporarily using `st.session_state`
* 🖥️ Clean and interactive UI built with Streamlit

## 🧠 How It Works

1. When the app runs, it checks if the `users` list exists in `st.session_state`.
2. If not, it initializes an empty list to store user data.
3. A **registration form** is displayed using `st.form()`.
4. When the user submits the form:

   * It checks if the username already exists.
   * If yes → shows *“Username already exists”*.
   * If not → saves the user and shows *“Successfully registered!!”*.
5. Finally, it displays all registered users for verification (for demo purposes).

## 📸 Output Preview

When you run the app, you’ll see:

* A registration form
* Status messages after registration
* A list of registered users

