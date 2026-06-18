from typing import List


class NetflixAccount:

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles: List[str] = []

    @property
    def password(self) -> str:
        return "********"

    @password.setter
    def password(self, new_password: str):
        if not isinstance(new_password, str) or len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self) -> str:
        return self.__plan

    @staticmethod
    def validate_email(email: str) -> bool:
        if not isinstance(email, str):
            return False
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name: str):
        if len(self.profiles) >= self.__class__.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        cleaned = profile_name.strip()
        if not cleaned:
            print("Tên profile không được để trống")
            return
        self.profiles.append(cleaned)
        print(f"Thêm profile thành công: {cleaned}")

    def upgrade_plan(self, new_plan: str):
        allowed = ("Basic", "Standard", "Premium")
        if new_plan not in allowed:
            print("Gói cước không hợp lệ. Chọn Basic, Standard hoặc Premium.")
            return
        self.__plan = new_plan
        print(f"Nâng cấp gói cước thành công: {self.__plan}")

    def display_info(self):
        """Print account information (email, masked password, plan, profiles)."""
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước hiện tại: {self.plan}")
        if self.profiles:
            print("Profiles:")
            for idx, p in enumerate(self.profiles, 1):
                print(f"  {idx}. {p}")
        else:
            print("Profiles: (chưa có)")


def main():
    current_account = None

    while True:
        print("===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            while True:
                email = input("Nhập email: ").strip()
                if not NetflixAccount.validate_email(email):
                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                    continue
                acct = NetflixAccount(email)
                while True:
                    pwd = input("Nhập mật khẩu (>=6 ký tự): ")
                    try:
                        acct.password = pwd
                        break
                    except ValueError as e:
                        print(e)
                        continue
                current_account = acct
                print("Đăng ký tài khoản thành công!")
                break

        elif choice == "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            name = input("Nhập tên profile mới: ")
            current_account.add_profile(name)

        elif choice == "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            print("Các gói: Basic, Standard, Premium")
            np = input("Chọn gói muốn nâng cấp: ").strip()
            current_account.upgrade_plan(np)

        elif choice == "5":
            print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")
            new_limit_str = input("Nhập giới hạn Profile mới: ").strip()
            try:
                new_limit = int(new_limit_str)
                if new_limit < 0:
                    print("Giới hạn không được âm")
                    continue
            except Exception:
                print("Giới hạn phải là một số nguyên hợp lệ")
                continue
            NetflixAccount.update_max_profiles(new_limit)
            print(
                f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-6.")


if __name__ == "__main__":
    main()
