from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options # 💡 新增這行：引入 Chrome 選項
import time

# --- 💡 關鍵解法 1：設定 Chrome 選項，解除自動播放限制 ---
chrome_options = Options()
chrome_options.add_argument("--autoplay-policy=no-user-gesture-required") 

# 1. 啟動 Chrome 瀏覽器並指定 driver 路徑與選項
driver_path = "./chromedriver-win64/chromedriver.exe"
service = Service(executable_path=driver_path)
driver = webdriver.Chrome(service=service, options=chrome_options) # 💡 這裡把 options 放進去

# 2. 前往你指定的 YouTube 網址
url = "https://www.youtube.com/watch?v=kYhh1PpsOg4&list=RDjeRu6h4XbUU&index=6"
print(f"正在開啟網址: {url}")
driver.get(url)

try:
    # 3. 等待網頁核心 <video> 元素出現，確保網頁有正確載入
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.TAG_NAME, "video"))
    )
    
    # --- 💡 關鍵解法 2：以防萬一，一看到影片元素就強制讓它播放 ---
    print("確保影片開始播放...")
    driver.execute_script("document.querySelector('video').play();")
    
    # --- 第一步：處理「跳過廣告」按鈕 ---
    print("等待『跳過廣告』按鈕出現...")
    try:
        skip_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "ytp-skip-ad-button"))
        )
        skip_button.click()
        print("✅ 已成功點擊『跳過廣告』！")
    except:
        print("💡 沒有遇到可跳過的廣告，繼續下一步...")

    # --- 第二步：等待 5 秒 ---
    print("⏳ 影片播放中，等待 5 秒鐘...")
    time.sleep(5)

    # --- 第三步：點擊「播放/暫停」按鈕 ---
    print("準備點擊『播放/暫停』按鈕...")
    # 改用 JavaScript 暫停，會比點擊按鈕更穩定（因為廣告可能會改變按鈕狀態）
    driver.execute_script("document.querySelector('video').pause();")
    print("✅ 已成功暫停影片！")

except Exception as e:
    print(f"❌ 執行過程中發生錯誤: {e}")

# 停留在畫面上 20 秒讓你確認結果，之後關閉瀏覽器
print("程式將於 10 秒後關閉...")
time.sleep(10)
driver.quit()