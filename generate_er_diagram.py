import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set up high-res figure
fig, ax = plt.subplots(figsize=(16, 12), dpi=300)
ax.set_xlim(0, 16)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(8, 11.5, "SENTINALX - Entity Relationship (ER) Diagram", 
        fontsize=18, fontweight='bold', ha='center', va='center', color='black')
ax.text(8, 11.1, "Relational Database Model (MySQL / sentiX Database)", 
        fontsize=11, fontstyle='italic', ha='center', va='center', color='black')

def draw_table(ax, x, y, width, height, title, columns):
    """Draw an ER table box with header and column listing"""
    # Header Box
    header_box = patches.Rectangle((x, y + height - 0.5), width, 0.5, 
                                   facecolor='#e2e8f0', edgecolor='black', linewidth=1.5)
    ax.add_patch(header_box)
    ax.text(x + width/2, y + height - 0.25, title, fontsize=10, fontweight='bold', 
            ha='center', va='center', color='black')
    
    # Body Box
    body_box = patches.Rectangle((x, y), width, height - 0.5, 
                                 facecolor='#ffffff', edgecolor='black', linewidth=1.5)
    ax.add_patch(body_box)
    
    # Columns Text
    line_height = (height - 0.6) / max(len(columns), 1)
    for i, col in enumerate(columns):
        pos_y = (y + height - 0.5) - 0.25 - (i * line_height)
        is_pk = "[PK]" in col
        is_fk = "[FK]" in col
        weight = 'bold' if is_pk else 'normal'
        ax.text(x + 0.15, pos_y, col, fontsize=8.5, fontweight=weight, 
                ha='left', va='center', color='black')

# Tables definition
# 1. ROLES
draw_table(ax, 0.8, 8.5, 3.0, 1.8, "ROLES", [
    "[PK] role_id : INT",
    "role_name : VARCHAR(50)"
])

# 2. USERS
draw_table(ax, 4.8, 7.8, 3.4, 2.9, "USERS", [
    "[PK] user_id : INT",
    "[FK] role_id : INT",
    "username : VARCHAR(50)",
    "password_hash : VARCHAR(255)",
    "email : VARCHAR(100)",
    "full_name : VARCHAR(100)",
    "is_active : TINYINT(1)",
    "created_at : DATETIME"
])

# 3. LOGIN_HISTORY
draw_table(ax, 0.8, 5.0, 3.2, 2.3, "LOGIN_HISTORY", [
    "[PK] history_id : INT",
    "[FK] user_id : INT",
    "login_time : DATETIME",
    "ip_address : VARCHAR(45)",
    "status : VARCHAR(20)"
])

# 4. NORMALIZED_LOGS
draw_table(ax, 12.0, 6.8, 3.4, 3.4, "NORMALIZED_LOGS", [
    "[PK] log_id : BIGINT",
    "timestamp : DATETIME",
    "severity : VARCHAR(20)",
    "event_type : VARCHAR(50)",
    "source_ip : VARCHAR(45)",
    "dest_ip : VARCHAR(45)",
    "protocol : VARCHAR(20)",
    "action : VARCHAR(50)",
    "message : TEXT"
])

# 5. ALERTS
draw_table(ax, 9.0, 2.0, 3.5, 3.4, "ALERTS", [
    "[PK] alert_id : INT",
    "[FK] log_id : BIGINT",
    "[FK] assigned_to : INT",
    "title : VARCHAR(200)",
    "severity : VARCHAR(20)",
    "status : VARCHAR(20)",
    "risk_score : DECIMAL(5,2)",
    "description : TEXT",
    "created_at : DATETIME"
])

# 6. INCIDENT_ALERTS (Junction)
draw_table(ax, 5.2, 2.6, 2.8, 1.9, "INCIDENT_ALERTS", [
    "[PK, FK] incident_id : INT",
    "[PK, FK] alert_id : INT"
])

# 7. INCIDENTS
draw_table(ax, 0.8, 1.6, 3.5, 3.1, "INCIDENTS", [
    "[PK] incident_id : INT",
    "[FK] assigned_to : INT",
    "[FK] created_by : INT",
    "title : VARCHAR(200)",
    "severity : VARCHAR(20)",
    "status : VARCHAR(20)",
    "risk_score : DECIMAL(5,2)",
    "created_at : DATETIME"
])

# Draw Connection Lines with Cardinality
def draw_line(ax, x1, y1, x2, y2, label1="1", label2="N", label_desc=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
    # Labels
    ax.text(x1 + (0.1 if x2 >= x1 else -0.2), y1 + (0.1 if y2 >= y1 else -0.2), label1, 
            fontsize=8.5, fontweight='bold', color='black')
    ax.text(x2 + (-0.2 if x2 >= x1 else 0.1), y2 + (-0.2 if y2 >= y1 else 0.1), label2, 
            fontsize=8.5, fontweight='bold', color='black')
    if label_desc:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.15, label_desc, fontsize=7.5, fontstyle='italic', 
                ha='center', color='black', backgroundcolor='white')

# ROLES (1) -> USERS (N)
draw_line(ax, 3.8, 9.4, 4.8, 9.4, "1", "N", "defines")

# USERS (1) -> LOGIN_HISTORY (N)
draw_line(ax, 4.8, 8.2, 4.0, 7.3)
draw_line(ax, 4.0, 7.3, 4.0, 6.2, "", "")
draw_line(ax, 4.0, 6.2, 4.0, 6.2, "1", "N", "logs in")

# NORMALIZED_LOGS (1) -> ALERTS (N)
draw_line(ax, 13.7, 6.8, 12.5, 4.5)
draw_line(ax, 12.5, 4.5, 12.5, 4.5, "1", "N", "triggers")

# USERS (1) -> ALERTS (N) (assigned_to)
draw_line(ax, 7.5, 7.8, 9.2, 5.0, "1", "N", "assigned to")

# USERS (1) -> INCIDENTS (N) (assigned_to)
draw_line(ax, 5.5, 7.8, 3.0, 4.7, "1", "N", "handles")

# INCIDENTS (1) -> INCIDENT_ALERTS (N)
draw_line(ax, 4.3, 3.4, 5.2, 3.4, "1", "N", "groups")

# ALERTS (1) -> INCIDENT_ALERTS (N)
draw_line(ax, 9.0, 3.4, 8.0, 3.4, "1", "N", "associated with")

plt.tight_layout()
plt.savefig('doc_assets/00_er_diagram.png', bbox_inches='tight')
plt.close()
print("ER Diagram generated successfully!")
