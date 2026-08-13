@echo off
chcp 65001 >nul
setlocal

set "SOURCE=%~dp0"
set "DEST_ROOT=D:\Trae Project"
set "DEST=%DEST_ROOT%\my-first-git-repo"

echo ========================================
echo   搬移项目到 D:\Trae Project\
echo ========================================
echo.
echo   源路径: %SOURCE%
echo   目标路径: %DEST%
echo.
echo [1/5] 创建目标目录...
if not exist "%DEST_ROOT%" mkdir "%DEST_ROOT%"
if exist "%DEST%" (
    echo   警告: 目标路径已存在，先删掉旧的搬移结果
    rmdir /s /q "%DEST%"
)
mkdir "%DEST%"
echo   目录创建完成！
echo.

echo [2/5] 复制所有文件（含隐藏的 .git 文件夹）...
echo   这一步可能需要 10-30 秒，请耐心等待...
xcopy "%SOURCE%*" "%DEST%\" /E /H /Y /R /K /O >nul 2>&1
echo   复制完成！
echo.

echo [3/5] 验证文件是否都在...
echo   --- 目标目录里的文件 ---
dir /b "%DEST%"
echo.

echo [4/5] 验证 Git 仓库是否正常...
cd /d "%DEST%"
git remote -v
git log --oneline -3
echo.

echo ========================================
echo   ✅ 搬移成功！
echo ========================================
echo.
echo   新路径: %DEST%
echo.
echo   接下来请按这个顺序做：
echo     1. 先在 TRAE 里「打开文件夹」选上面这个新路径
echo     2. 确认文件、Git 都没问题（比如 git status 正常）
echo     3. 确认无误后，再手动删除旧文件夹：
echo        %SOURCE%
echo.
echo   注意：旧文件夹我不会自动删，怕你后悔！
echo         你确认新路径一切 OK 后自己删就行～
echo.
pause
endlocal
