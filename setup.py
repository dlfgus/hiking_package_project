# setup.py
# pip install . 명령으로 패키지를 설치할 수 있도록 설정하는 파일입니다.

from setuptools import setup

setup(
    name='hiking_manager',
    version='1.0.0',
    author='윤일현',
    author_email='dlfgus06@kku.ac.kr',
    description='등산 기록 관리 패키지',
    packages=['hiking_package'],
    install_requires=[],
    python_requires='>=3.8',
)
