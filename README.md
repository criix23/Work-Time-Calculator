# ⏱️ Arbeitszeitsrechner (Work Time Calculator)

A simple and intuitive desktop application to calculate and track your work hours, built with Python and Flet.

![Application Screenshot](app_screenshot.png)

## 📜 Description

The **Arbeitszeitsrechner** is a user-friendly tool designed to help you easily calculate your net working hours. Enter your start and end times, and the application will automatically compute the duration, breaks, and the difference from your target hours. It also provides suggestions for different end times based on common work durations.

The application is designed with German labor laws in mind, including specific regulations for employees under 18.

## ✨ Features

- **Automatic Time Calculation:** Calculates gross and net work hours based on start and end times.
- **Break Calculation:** Automatically determines the legally required break time. It distinguishes between users over and under 18, according to the German Youth Labor Protection Act (*Jugendarbeitsschutzgesetz*).
- **Manual Break Input:** Option to enter a custom break duration in minutes.
- **Work Time Suggestions:** Provides suggestions for when you would finish your workday for different scenarios (e.g., 6, 8, 9, or 10 hours of work), including calculated breaks.
- **Responsive UI:** The interface is designed to be responsive and works well on different screen sizes.
- **Dark Mode:** Comes with a sleek dark theme for comfortable use.
- **Custom Font:** Includes a unique font for a different user experience.

## 🛠️ Technologies Used

- **Python:** The core programming language.
- **Flet:** The framework used to build the cross-platform desktop application.
- **PyInstaller:** Used for packaging the application into a standalone executable.

## 🚀 How to Run

### From the Executable

You can find the standalone executable in the `dist/` directory. Simply run `ArbeitszeitRechner.exe` (on Windows) to start the application.

### From Source

If you want to run the application from the source code, you need to have Python and the required dependencies installed.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/criix23/Work-Time-Calculator.git
    cd Arbeitszeitsrechner
    ```

2.  **Set up a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install flet
    ```

4.  **Run the application:**
    ```bash
    python arbeitszeit.py
    ```

