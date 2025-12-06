import random

def generate_mock_navigation_response():
    current_direction = random.choice(["STRAIGHT", "LEFT", "RIGHT"])
    
    angle_map = {
        "RIGHT": 30.0,
        "LEFT": -30.0,
        "STRAIGHT": 0.0
    }
    
    text_map = {
        "STRAIGHT": "직진하세요.",
        "LEFT": "왼쪽으로 이동하세요.",
        "RIGHT": "오른쪽 복도로 이동하세요.",
        "TURN_BACK": "뒤돌아서 이동하세요.",
        "STAIRS_UP": "계단으로 올라가세요.",
        "STAIRS_DOWN": "계단으로 내려가세요."
    }
    
    return {
        "schema_version": 1,
        "current_node": 4106,
        "next_node": 4103,
        "move_instruction": {
            "direction_type": current_direction,
            "angle_deg": angle_map.get(current_direction, 0.0),
            "text_ko": text_map.get(current_direction, "이동하세요.")
        },
        "route_summary": {
            "current_step": 1,
            "total_steps": 3,
            "remaining_steps_text": "엘리베이터 → 4층 410호 → 7층 7201호 순으로 이동",
            "via_nodes": [4150, 410, 7201]
        }
    }

