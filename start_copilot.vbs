Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "cmd.exe /k cd /d D:\work\saksoft-copilot && venv\Scripts\activate && streamlit run app.py", 1, False