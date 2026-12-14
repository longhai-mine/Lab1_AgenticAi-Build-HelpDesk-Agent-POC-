"""Run the fictional helpdesk agent from a terminal."""

from getpass import getpass

from .agent import HelpdeskAgent
from .tools import authenticate_player, create_account


def main() -> None:
    print("Xin chào! Mình là Rift Support, trợ lý hỗ trợ người chơi League of Legends.")
    print("Đây là bản demo học tập. Không nhập mật khẩu Riot thật.")
    mode = input("Chọn [1] đăng nhập demo hoặc [2] tạo tài khoản mới: ").strip()
    if mode == "2":
        player_tag = input("Riot ID demo mới (Tên#Tag): ").strip()
        created = create_account(player_tag)
        if not created.get("created"):
            print(created.get("error", "Không tạo được tài khoản."))
            return
        print(f"Tài khoản đã tạo. Mã demo (hãy lưu lại): {created['demo_code']}")
        auth = authenticate_player(player_tag, created["demo_code"])
    else:
        player_tag = input("Đăng nhập bằng Riot ID demo (Tên#Tag): ").strip()
        demo_code = getpass("Mã truy cập demo: ")
        auth = authenticate_player(player_tag, demo_code)
    if not auth.get("authenticated"):
        print("Không xác thực được tài khoản demo. Kết thúc phiên.")
        return

    print(f"Đã đăng nhập: {auth['player_tag']}")
    print("Mình có thể giúp bạn với: 1) Meta  2) Lên đồ  3) Khuyến mãi  4) Skin  5) Giao dịch")
    print("Bạn có thể hỏi tự nhiên hoặc nhập 'quit' để kết thúc.")
    agent = HelpdeskAgent(auth["player_tag"])
    while True:
        try:
            message = input("Bạn: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nTạm biệt!")
            break
        if message.casefold() in {"quit", "exit", "thoát"}:
            print("Tạm biệt!")
            break
        if message:
            try:
                print(f"Rift Support: {agent.reply(message)}")
            except Exception as error:  # Surface setup/API errors without dumping credentials.
                print(f"Không gọi được LLM: {type(error).__name__}. Kiểm tra API key, model và kết nối.")


if __name__ == "__main__":
    main()
