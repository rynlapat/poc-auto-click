import pyautogui
import time
import subprocess

def open_app_via_dock_direct_click(template_filename="calculator_icon.png", confidence=0.60):
    """
    ค้นหาไอคอน Calculator โดยไม่มีการจำกัด Region และใช้พิกัด Scaled เพื่อสั่งคลิก
    """
    
    # กำหนด Scale Factor (มักเป็น 2)
    SCALE_FACTOR = 2 
    
    print(f"กำลังค้นหาไอคอน '{template_filename}' บนหน้าจอทั้งหมด...")
    
    # 1. ค้นหาไอคอนบนหน้าจอทั้งหมด (ยกเลิก Region Search)
    icon_location = pyautogui.locateOnScreen(
        template_filename, 
        confidence=confidence, # ใช้ 0.60 (หรือ 0.65 ตามผลลัพธ์เดิม) เพื่อเพิ่มโอกาสค้นหา
        grayscale=True,
    )

    if icon_location is not None:
        # 2. คำนวณจุดกึ่งกลางของไอคอน (พิกัดนี้คือ Scaled Coordinates)
        center_x_scaled, center_y_scaled = pyautogui.center(icon_location)
        
        # 3. คำนวณพิกัด Unscaled (ค่าจริง) เพื่อแสดงผลใน Output
        center_x_unscaled = center_x_scaled // SCALE_FACTOR
        center_y_unscaled = center_y_scaled // SCALE_FACTOR
        
        print(f"✅ พบไอคอนที่พิกัด (Scaled): X={center_x_scaled}, Y={center_y_scaled}")
        print(f"   (พิกัดจริง Unscaled คือ: X={center_x_unscaled}, Y={center_y_unscaled})")

        # --- ส่วนของการคลิกเมาส์ ---
        
        # **วิธีแก้ไข:** ใช้ pyautogui.click() โดยตรง (ไม่ต้องใช้ moveTo ก่อน)
        # และส่งพิกัด Unscaled (ค่าจริง) เข้าไป เพื่อให้ PyAutoGUI ทำการ Scaling ให้เอง
        
        pyautogui.click(center_x_unscaled, center_y_unscaled, button='left')
        time.sleep(0.5) 
        
        print("▶️ การจำลองการคลิก 1 ครั้งเสร็จสมบูรณ์")
        
    else:
        print(f"⚠️ ไม่พบไอคอน '{template_filename}' ที่ความมั่นใจ >= {confidence:.2f}")

    
# --- เรียกใช้ฟังก์ชันหลัก ---

# ใช้ confidence 0.60 เป็นค่าที่ปลอดภัยกว่า 0.25 
open_app_via_dock_direct_click(template_filename="calculator_icon.png", confidence=0.60)