import os
import sys
import subprocess
import shutil

def main():
    print("=" * 60)
    print(" 🚀 Todo List 실행 파일 (.exe / 앱) 빌더 ")
    print("=" * 60)

    # PyInstaller 패키지 확인 및 설치
    try:
        import PyInstaller
        print("[✓] PyInstaller 감지됨.")
    except ImportError:
        print("[!] PyInstaller가 설치되어 있지 않습니다. 설치를 시도합니다...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller", "pywebview"])
        except subprocess.CalledProcessError:
            print("[!] 시스템 이외 환경 옵션으로 재시도합니다...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller", "pywebview", "--break-system-packages"])
        print("[✓] 의존성 패키지 설치 완료.")

    app_script = "app.py"
    app_name = "TodoListApp"

    # 이전 dist/build 폴더 청소
    dist_dir = os.path.join(os.getcwd(), "dist")
    if os.path.exists(dist_dir):
        try:
            shutil.rmtree(dist_dir)
        except Exception as e:
            print(f"dist 폴더 정리 중... {e}")

    # PyInstaller 빌드 명령 구성
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "-y",
        "--onefile",
        "--noconsole",
        "--clean",
        "--name", app_name,
        app_script
    ]

    print(f"\n[▶] 빌드 시작: {' '.join(cmd)}")
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("\n" + "=" * 60)
        print(" 🎉 빌드가 성공적으로 완료되었습니다!")
        print(f" 📂 생성된 실행 파일 위치: {dist_dir}")
        
        target_ext = ".exe" if sys.platform.startswith("win") else ""
        exe_path = os.path.join(dist_dir, f"{app_name}{target_ext}")
        print(f" 📌 실행 파일 경로: {exe_path}")
        print("=" * 60)
    else:
        print("\n[✕] 빌드 실패! 로그를 확인해 주세요.")

if __name__ == "__main__":
    main()
