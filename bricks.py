import math

# ---- Wall Dimensions ----
wall_height = float(input("Enter wall height (in feet): "))
wall_width = float(input("Enter wall width (in feet): "))

# ---- Brick Dimensions ----
brick_length = float(input("Enter brick length (in inches): "))
brick_width = float(input("Enter brick width (in inches): "))

# ---- Step 1: Total Wall Area ----
total_wall_area = wall_height * wall_width
print("\nTotal Wall Area:", total_wall_area, "sq ft")

# ---- Step 2: Brick Area ----
brick_area_inches = brick_length * brick_width
brick_area_feet = brick_area_inches / 144  # Convert to sq ft
print("Brick Area (face of brick):", round(brick_area_feet,4), "sq ft")

# ---- Step 3: Total Bricks for Full Wall ----
total_bricks_wall = math.ceil(total_wall_area / brick_area_feet)
print("Total bricks required for full wall:", total_bricks_wall)

# ---- Step 4: Exclude Windows ----
num_windows = int(input("\nEnter number of windows: "))
total_window_area = 0
for i in range(1, num_windows+1):
    win_h = float(input(f"Enter height of window {i} (ft): "))
    win_w = float(input(f"Enter width of window {i} (ft): "))
    total_window_area += win_h * win_w

bricks_for_windows = math.ceil(total_window_area / brick_area_feet)
print("Total window area:", total_window_area, "sq ft")
print("Bricks excluded for windows:", bricks_for_windows)

# ---- Step 5: Exclude Doors ----
num_doors = int(input("\nEnter number of doors: "))
total_door_area = 0
for i in range(1, num_doors+1):
    door_h = float(input(f"Enter height of door {i} (ft): "))
    door_w = float(input(f"Enter width of door {i} (ft): "))
    total_door_area += door_h * door_w

bricks_for_doors = math.ceil(total_door_area / brick_area_feet)
print("Total door area:", total_door_area, "sq ft")
print("Bricks excluded for doors:", bricks_for_doors)

# ---- Step 6: Net Bricks Required ----
net_bricks = total_bricks_wall - bricks_for_windows - bricks_for_doors
print("\nNumber of bricks required after excluding windows and doors:", net_bricks)