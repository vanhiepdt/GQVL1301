"""
Number Service - Chuyển số sang chữ tiếng Việt
"""


class NumberService:
    """Service for number to text conversion"""
    
    # Đơn vị
    UNITS = ["", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
    
    # Hàng lớn
    SCALES = ["", "nghìn", "triệu", "tỷ", "nghìn tỷ", "triệu tỷ"]
    
    @staticmethod
    def _read_group(number: int) -> str:
        """
        Đọc một nhóm 3 chữ số
        
        Args:
            number: Số từ 0-999
            
        Returns:
            Chuỗi đọc số
        """
        result = []
        
        # Hàng trăm
        hundred = number // 100
        if hundred > 0:
            result.append(NumberService.UNITS[hundred])
            result.append("trăm")
        
        # Hàng chục
        ten = (number % 100) // 10
        unit = number % 10
        
        if ten > 1:
            result.append(NumberService.UNITS[ten])
            result.append("mươi")
            if unit == 1:
                result.append("mốt")
            elif unit == 5 and ten > 0:
                result.append("lăm")
            elif unit > 0:
                result.append(NumberService.UNITS[unit])
        elif ten == 1:
            result.append("mười")
            if unit == 5:
                result.append("lăm")
            elif unit > 0:
                result.append(NumberService.UNITS[unit])
        else:  # ten == 0
            if hundred > 0 and unit > 0:
                result.append("lẻ")
            if unit > 0:
                result.append(NumberService.UNITS[unit])
        
        return " ".join(result)
    
    @staticmethod
    def number_to_text(number: int) -> str:
        """
        Chuyển số thành chữ tiếng Việt
        
        Args:
            number: Số nguyên (VD: 50000000)
            
        Returns:
            Chuỗi chữ (VD: "Năm mươi triệu đồng")
        """
        if number == 0:
            return "Không đồng"
        
        if number < 0:
            return "Số âm không hợp lệ"
        
        # Tách thành các nhóm 3 chữ số
        groups = []
        temp = number
        while temp > 0:
            groups.append(temp % 1000)
            temp //= 1000
        
        # Đọc từng nhóm
        result = []
        for i in range(len(groups) - 1, -1, -1):
            if groups[i] > 0:
                group_text = NumberService._read_group(groups[i])
                result.append(group_text)
                if i > 0:
                    result.append(NumberService.SCALES[i])
        
        # Viết hoa chữ cái đầu
        text = " ".join(result)
        text = text[0].upper() + text[1:] if text else ""
        
        # Thêm "đồng"
        text += " đồng"
        
        return text
    
    @staticmethod
    def format_currency(number: int) -> str:
        """
        Format số tiền với dấu phẩy
        
        Args:
            number: Số tiền (VD: 50000000)
            
        Returns:
            Chuỗi format (VD: "50,000,000")
        """
        return "{:,}".format(number)

