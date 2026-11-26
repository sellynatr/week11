import pandas as pd


def 정제(df):
    정제된_df = df.copy()

    정제된_df = 정제된_df.dropna(subset=["점수"])
    print("점수 결측치 삭제 후:", len(정제된_df), "행")

    정제된_df = 정제된_df.drop_duplicates()
    print("중복 행 삭제 후:", len(정제된_df), "행")

    정제된_df["반"] = 정제된_df["반"].str.strip()
    정제된_df["과목"] = 정제된_df["과목"].str.strip()
    print("공백 제거 후:", len(정제된_df), "행")

    정제된_df = 정제된_df[정제된_df["점수"].between(0, 100)]
    print("점수 범위 확인 후:", len(정제된_df), "행")

    return 정제된_df


def 반별평균(df):
    표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(표)
    return 표["mean"]


df = 정제(pd.read_csv("scores_2026.csv"))

수학_df = df[df["과목"] == "수학"]
print(len(수학_df))

반1_90점이상_df = df[(df["반"] == "1반") & (df["점수"] >= 90)]

반별평균(df)
# 합계 검증
print(df.groupby("반")["점수"].sum().sum())
print(df["점수"].sum())
print(df.groupby("반")["점수"].count().sum())
print(len(df))

# 스팟 체크
print(df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"])

미니 = 정제(pd.read_csv("mini.csv"))
print(반별평균(미니))