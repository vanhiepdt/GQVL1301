"""
Loan Service - Business logic cho khoản vay
"""

from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta


class LoanService:
    """Service xử lý logic nghiệp vụ khoản vay"""
    
    @staticmethod
    def calculate_repayment_period(term_months: int) -> int:
        """
        Tính định kỳ hạn trả nợ gốc

        Logic:
        - Thời hạn vay từ 24 tháng trở xuống: phân kỳ = thời gian cho vay (= term_months)
        - Thời hạn vay trên 24 tháng đến 60 tháng: định kỳ hạn trả nợ gốc 24 tháng/kỳ
        - Thời hạn vay trên 60 tháng: định kỳ hạn trả nợ gốc 36 tháng/kỳ

        Args:
            term_months: Thời hạn vay (tháng)

        Returns:
            Định kỳ hạn trả nợ gốc (tháng/kỳ)
        """
        if term_months <= 24:
            return term_months  # Phân kỳ = thời gian cho vay
        elif term_months <= 60:
            return 24  # 24 tháng/kỳ
        else:
            return 36  # 36 tháng/kỳ
    
    @staticmethod
    def calculate_final_repayment_date(disbursement_date: date, term_months: int) -> date:
        """
        Tính hạn trả nợ cuối cùng
        
        Args:
            disbursement_date: Ngày giải ngân
            term_months: Thời hạn vay (tháng)
            
        Returns:
            Hạn trả nợ cuối cùng
        """
        return disbursement_date + relativedelta(months=term_months)
    
    @staticmethod
    def number_to_vietnamese_words(number: int) -> str:
        """
        Chuyển số tiền sang chữ tiếng Việt
        
        Args:
            number: Số tiền (VNĐ)
            
        Returns:
            Số tiền bằng chữ
            
        Examples:
            50000000 -> "Năm mươi triệu đồng"
            100000000 -> "Một trăm triệu đồng"
            123456789 -> "Một trăm hai mươi ba triệu bốn trăm năm mươi sáu nghìn bảy trăm tám mươi chín đồng"
        """
        if number == 0:
            return "Không đồng"
        
        # Đơn vị
        units = ["", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
        
        # Hàng
        levels = ["", "nghìn", "triệu", "tỷ"]
        
        def read_group(n):
            """Đọc nhóm 3 chữ số"""
            result = ""
            hundred = n // 100
            ten = (n % 100) // 10
            unit = n % 10
            
            if hundred > 0:
                result += units[hundred] + " trăm"
                if ten == 0 and unit > 0:
                    result += " lẻ"
            
            if ten > 1:
                result += (" " if result else "") + units[ten] + " mươi"
                if unit == 1:
                    result += " mốt"
                elif unit == 5:
                    result += " lăm"
                elif unit > 0:
                    result += " " + units[unit]
            elif ten == 1:
                result += (" " if result else "") + "mười"
                if unit == 5:
                    result += " lăm"
                elif unit > 0:
                    result += " " + units[unit]
            elif unit > 0:
                result += (" " if result else "") + units[unit]
            
            return result.strip()
        
        # Chia số thành các nhóm 3 chữ số
        groups = []
        while number > 0:
            groups.append(number % 1000)
            number //= 1000
        
        # Đọc từng nhóm
        result_parts = []
        for i in range(len(groups) - 1, -1, -1):
            if groups[i] > 0:
                group_text = read_group(groups[i])
                if i > 0:
                    group_text += " " + levels[i]
                result_parts.append(group_text)
        
        result = " ".join(result_parts)
        
        # Viết hoa chữ cái đầu
        result = result[0].upper() + result[1:] if result else ""
        
        # Thêm "đồng" vào cuối
        result += " đồng"

        return result

    @staticmethod
    def calculate_id_card_expiry(date_of_birth: date, issue_date: date) -> date:
        """
        Tính thời hạn căn cước công dân

        Logic:
        - Thẻ Căn cước gắn chip được in sẵn thời hạn sử dụng trên thẻ
        - Quy định cấp đổi khi tròn 14, 25, 40, 60 tuổi
        - Nếu cấp trong vòng 2 năm trước mốc tuổi quy định thì được dùng đến mốc tiếp theo

        Args:
            date_of_birth: Ngày sinh
            issue_date: Ngày cấp

        Returns:
            Ngày hết hạn căn cước
        """
        # Các mốc tuổi cấp đổi
        age_milestones = [14, 25, 40, 60]

        # Tính tuổi tại ngày cấp
        age_at_issue = (issue_date - date_of_birth).days // 365

        # Tìm mốc tuổi tiếp theo
        next_milestone = None
        for milestone in age_milestones:
            if age_at_issue < milestone:
                next_milestone = milestone
                break

        # Nếu đã quá 60 tuổi, thẻ không có thời hạn (hoặc có thể set 100 năm)
        if next_milestone is None:
            # Không có thời hạn, set 100 năm
            return date_of_birth + relativedelta(years=100)

        # Kiểm tra xem có cấp trong vòng 2 năm trước mốc không
        years_to_milestone = next_milestone - age_at_issue

        if years_to_milestone <= 2:
            # Được dùng đến mốc tiếp theo
            # Tìm mốc sau next_milestone
            next_next_milestone = None
            for milestone in age_milestones:
                if milestone > next_milestone:
                    next_next_milestone = milestone
                    break

            if next_next_milestone:
                expiry_date = date_of_birth + relativedelta(years=next_next_milestone)
            else:
                # Không có mốc tiếp theo, set 100 năm
                expiry_date = date_of_birth + relativedelta(years=100)
        else:
            # Dùng đến mốc hiện tại
            expiry_date = date_of_birth + relativedelta(years=next_milestone)

        return expiry_date

    @staticmethod
    def calculate_repayment_schedule(
        loan_amount: int,
        disbursement_date: date,
        term_months: int,
        repayment_period_months: int
    ) -> list:
        """
        Tính lịch trả nợ

        Logic:
        - Ngày trả nợ đầu tiên = ngày giải ngân + kỳ hạn trả nợ
        - Số tiền trả mỗi kỳ làm tròn đến hàng trăm nghìn
        - Kỳ cuối cùng = số tiền còn lại

        Args:
            loan_amount: Số tiền vay
            disbursement_date: Ngày giải ngân
            term_months: Thời hạn vay (tháng)
            repayment_period_months: Kỳ hạn trả nợ (tháng/kỳ)

        Returns:
            Danh sách các kỳ trả nợ [{"period": 1, "date": "2024-01-01", "amount": 10000000}, ...]
        """
        # Tính số kỳ trả nợ
        num_periods = term_months // repayment_period_months
        if term_months % repayment_period_months > 0:
            num_periods += 1

        # Số tiền trả mỗi kỳ (làm tròn đến hàng trăm nghìn)
        amount_per_period = (loan_amount // num_periods // 100000) * 100000

        schedule = []
        total_paid = 0

        for i in range(num_periods):
            period_num = i + 1

            # Tính ngày trả nợ
            payment_date = disbursement_date + relativedelta(months=repayment_period_months * period_num)

            # Kỳ cuối cùng = số tiền còn lại
            if period_num == num_periods:
                amount = loan_amount - total_paid
            else:
                amount = amount_per_period
                total_paid += amount

            schedule.append({
                "period": period_num,
                "date": payment_date.isoformat(),
                "amount": amount
            })

        return schedule

    @staticmethod
    def format_repayment_schedule(schedule: list) -> str:
        """
        Format lịch trả nợ thành chuỗi text theo định dạng yêu cầu

        Format:
        - Ngày ......../........./........, số tiền:…………................. đồng.
        - Ngày ......../........./........, số tiền:…………................. đồng.

        Args:
            schedule: Danh sách các kỳ trả nợ từ calculate_repayment_schedule()

        Returns:
            Chuỗi text đã format
        """
        lines = []
        for item in schedule:
            # Parse date string
            date_obj = datetime.strptime(item['date'], '%Y-%m-%d')
            date_str = date_obj.strftime('%d/%m/%Y')

            # Format số tiền với dấu phân cách hàng nghìn
            amount = item['amount']
            amount_str = f"{amount:,}".replace(',', '.')

            # Tạo dòng text
            line = f"\t- Ngày {date_str}, số tiền: {amount_str} đồng."
            lines.append(line)

        return '\n'.join(lines)

