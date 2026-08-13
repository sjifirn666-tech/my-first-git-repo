@echo off
chcp 65001 >nul
echo ========================================
echo   正在安装音乐生成所需的 Python 库
echo   请耐心等待，需要 1-3 分钟...
echo ========================================
echo.

echo [1/4] 升级 pip...
python -m pip install --upgrade pip

echo.
echo [2/4] 安装 numpy（数学计算基础库）...
python -m pip install numpy

echo.
echo [3/4] 安装 pretty_midi（MIDI 读写）...
python -m pip install pretty_midi

echo.
echo [4/4] 安装 music21 和 MIDIUtil...
python -m pip install music21 midiutil

echo.
echo ========================================
echo   安装完成！验证中...
echo ========================================
echo.

python -c "import numpy;   print('[OK] numpy   版本:', numpy.__version__)"
python -c "import pretty_midi; print('[OK] pretty_midi 版本:', pretty_midi.__version__)"
python -c "import music21; print('[OK] music21 版本:', music21.__version__)"
python -c "from midiutil import MIDIFile; print('[OK] MIDIUtil 导入成功')"

echo.
echo ========================================
echo   全部完成！按任意键退出...
echo ========================================
pause >nul
