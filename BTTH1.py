raw_logs = []
processed_logs = []

def clean_raw_data() -> None:
   
    global raw_logs
    print("\n--- NẠP DỮ LIỆU LOG ---")
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    
    remove_chars = "!@#$"
    translation_table = str.maketrans('', '', remove_chars)
    
    cleaned_string = log_input.translate(translation_table)
    
    raw_logs = [log.strip() for log in cleaned_string.split(';') if log.strip()]
    
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_warning_logs() -> None:
    
    global raw_logs, processed_logs
    
    if not raw_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    print("\n--- LỌC CẢNH BÁO ---")
    
    processed_logs = [
        log for log in raw_logs 
        if "error" in log.lower() or "critical" in log.lower()
    ]
    
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def mask_ip_addresses() -> list:
    
    global raw_logs, processed_logs
    
    if not raw_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []
        
    if not processed_logs:
        print("\nChưa có dữ liệu cảnh báo, vui lòng thực hiện chức năng 2.")
        return []

    print("\n--- MÃ HÓA IP ---")
    masked_logs = []
    
    for log in processed_logs:
        words = log.split()
        masked_log = log
        
        for word in words:
            if word.count('.') == 3:
                parts = word.split('.')
                masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                masked_log = masked_log.replace(word, masked_ip)
                
        masked_logs.append(masked_log)
    
    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_logs, 1):
        print(f"{idx}. {log}")
        
    return masked_logs

def main() -> None:
    
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            clean_raw_data()
        elif choice == '2':
            filter_warning_logs()
        elif choice == '3':
            final_logs = mask_ip_addresses() 
        elif choice == '4':
            print("\nĐóng hệ thống. Cảm ơn bạn đã sử dụng Security Log Analyzer!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main() 
    