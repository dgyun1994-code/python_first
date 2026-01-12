# seoul_temp.csv 파일 읽기 (경로: D:\2025_langchain_aivision\python)
print("\n" * 20)

with open("./seoul_temp.csv", "a", encoding="utf-8") as f:
    f.write("\n파일입출력 테스트입니다.")
    f.write(" 잘 됐으면 좋겠습니다\n")

print("종료1 : 이어쓰기를 완료했습니다.")

with open("./seoul_temp.csv", "a", encoding="utf-8") as f:
    f.write("\n다섯번 째 줄")
    f.write("\n여섯번 째 줄")

print("종료2 : 두번 째 이어쓰기를 완료했습니다.")

with open("./seoul_temp.csv", "r", encoding="utf-8") as f:
    content = ""
    for line in f:
        content += line

print(content)
