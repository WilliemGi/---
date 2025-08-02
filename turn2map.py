import glob
import os

import folium
import pandas as pd


def create_and_save_map(csv_file_path):
    """
    從指定的CSV檔案讀取經緯度資料，並使用folium建立一個互動式地圖，
    然後將地圖儲存為一個與CSV同名的HTML檔案。

    Args:
        csv_file_path (str): 包含經緯度資料的CSV檔案路徑。
    """
    df = None
    try:
        # 1. 讀取CSV檔案，先嘗試 utf-8
        try:
            df = pd.read_csv(csv_file_path)
            print(f"成功讀取檔案: {csv_file_path} (編碼: utf-8)")
        except UnicodeDecodeError:
            # 如果 utf-8 失敗，嘗試 Big5 (繁體中文常見編碼)
            df = pd.read_csv(csv_file_path, encoding="big5")
            print(f"成功讀取檔案: {csv_file_path} (編碼: Big5)")

        print("檔案前5行資料:")
        print(df.head())

        # 檢查經緯度欄位是否存在
        if "latitude" not in df.columns or "longitude" not in df.columns:
            print(
                f"錯誤: CSV檔案 '{csv_file_path}' 中缺少 'latitude' 或 'longitude' 欄位。"
            )
            return

        # 如果檔案為空，則跳過
        if df.empty:
            print(f"警告: CSV檔案 '{csv_file_path}' 中沒有資料，已跳過。")
            return

        # 2. 初始化地圖
        # 使用第一個點的經緯度作為地圖的中心點
        center_lat = df.loc[0, "latitude"]
        center_lon = df.loc[0, "longitude"]

        m = folium.Map(location=[center_lat, center_lon], zoom_start=12)
        print(f"地圖已初始化，中心點: ({center_lat}, {center_lon})")

        # 3. 遍歷數據並在地圖上標記點
        for index, row in df.iterrows():
            marker_lat = row["latitude"]
            marker_lon = row["longitude"]

            # 使用 '設置手機標示牌地點' 或 'Unnamed: 3' 作為彈出視窗文字，如果存在的話
            if "設置手機標示牌地點" in df.columns:
                popup_text = f"地點: {row['設置手機標示牌地點']}"
            elif "Unnamed: 3" in df.columns:
                popup_text = f"地點: {row['Unnamed: 3']}"
            else:
                popup_text = f"點 {index+1}"

            folium.Marker(
                location=[marker_lat, marker_lon], popup=popup_text, tooltip=popup_text
            ).add_to(m)

        print(f"已在地圖上標記 {len(df)} 個點。")

        # 4. 根據CSV檔名生成HTML檔名並儲存地圖
        base_name = os.path.basename(csv_file_path)
        html_file_path = base_name.replace(".csv", ".html")
        m.save(html_file_path)
        print(f"地圖已儲存至: {html_file_path}")
        print("-" * 50)

    except FileNotFoundError:
        print(f"錯誤: 找不到檔案 {csv_file_path}。請確保檔案位於正確的路徑。")
    except Exception as e:
        print(f"處理檔案 '{csv_file_path}' 時發生錯誤: {e}")
        print("-" * 50)


if __name__ == "__main__":
    database_dir = "database"
    if not os.path.exists(database_dir):
        print(
            f"錯誤: 找不到資料夾 '{database_dir}'。請創建一個名為 '{database_dir}' 的資料夾並放入您的CSV檔案。"
        )
    else:
        csv_files = glob.glob(os.path.join(database_dir, "*.csv"))
        if not csv_files:
            print(f"在資料夾 '{database_dir}' 中找不到任何 .csv 檔案。")
        else:
            print("🚀 開始處理所有CSV檔案...")
            print("-" * 50)
            for file_path in csv_files:
                create_and_save_map(file_path)

            print("🎉 所有檔案處理完成。")
            print("🎉 所有檔案處理完成。")
