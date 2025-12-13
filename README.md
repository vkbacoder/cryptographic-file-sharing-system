# Cryptographic File Sharing System

A secure web-based platform for sharing sensitive files between users and groups, leveraging cryptographic techniques for data integrity and security. Built with Django.

## Features

- **User Authentication**: Secure signup and login functionality.
- **Secure File Sharing**: Upload and send files to specific users.
- **Group Sharing**: Create groups, add members, and share files within the group.
- **Cryptographic Security**:
  - Uses keys (Private/Public) for group members.
  - File integrity verification using hashing (likely ECDSA based on file names `ecsigning.py`, `ecverify.py`).
- **Admin Dashboard**: comprehensive admin controls for managing users and complaints.
- **Complaint System**: Users can raise complaints, and admins can respond.
- **Performance Metrics**: Dashboard for visualizing system performance (via `PFE.py` using Dash/Plotly).

## Technology Stack

- **Backend**: Python, Django
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite (default)
- **Cryptography**: Python cryptography libraries (implied)
- **Visualization**: Dash, Plotly, Matplotlib, Seaborn

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/vkbacoder/cryptographic-file-sharing-system.git
    cd cryptographic-file-sharing-system
    ```

2.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run Migrations:**

    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

4.  **Run the Server:**

    ```bash
    python manage.py runserver
    ```

5.  **Access the Application:**
    Open your browser and navigate to `http://127.0.0.1:8000/`.

## Usage

- **Admin**: Login to manage users and view complaints.
- **User**: Register/Login to upload files, join groups, and share documents securely.
