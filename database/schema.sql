-- ============================================================
-- 剧本杀 & 密室门店综合管理系统 - 数据库建表脚本
-- 技术栈: SQLite / MySQL 通用
-- 生成日期: 2026-06-22
-- ============================================================

-- 如果已存在则删除（开发环境使用，生产环境请注释掉）
DROP TABLE IF EXISTS statistics;
DROP TABLE IF EXISTS point;
DROP TABLE IF EXISTS settlement;
DROP TABLE IF EXISTS review;
DROP TABLE IF EXISTS inventory;
DROP TABLE IF EXISTS booking;
DROP TABLE IF EXISTS team;
DROP TABLE IF EXISTS schedule;
DROP TABLE IF EXISTS session;
DROP TABLE IF EXISTS inventory_log;
DROP TABLE IF EXISTS script;
DROP TABLE IF EXISTS room;
DROP TABLE IF EXISTS host;
DROP TABLE IF EXISTS member;
DROP TABLE IF EXISTS player;

-- ============================================================
-- 1. 玩家表（非会员顾客）
-- ============================================================
CREATE TABLE player (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nickname    VARCHAR(50)  NOT NULL              COMMENT '昵称',
    phone       VARCHAR(20)  NOT NULL UNIQUE       COMMENT '手机号',
    gender      VARCHAR(4)                         COMMENT '性别',
    note        VARCHAR(200)                       COMMENT '备注',
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 2. 会员表
-- ============================================================
CREATE TABLE member (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         VARCHAR(50)  NOT NULL              COMMENT '姓名',
    phone        VARCHAR(20)  NOT NULL UNIQUE       COMMENT '手机号',
    level        VARCHAR(20)  DEFAULT '普通会员'     COMMENT '会员等级:普通会员/银卡会员/金卡会员/钻石会员',
    balance      REAL         DEFAULT 0.0           COMMENT '账户余额',
    total_points INTEGER      DEFAULT 0             COMMENT '累计积分',
    gender       VARCHAR(4)                         COMMENT '性别',
    created_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 3. DM/主持人表
-- ============================================================
CREATE TABLE host (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        VARCHAR(50)  NOT NULL               COMMENT '姓名',
    phone       VARCHAR(20)                         COMMENT '手机号',
    skill_tags  VARCHAR(200)                        COMMENT '擅长标签(逗号分隔)',
    status      VARCHAR(10)  DEFAULT '在岗'          COMMENT '状态:在岗/休息/离职',
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 4. 房间表
-- ============================================================
CREATE TABLE room (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        VARCHAR(50)  NOT NULL               COMMENT '房间名',
    room_type   VARCHAR(20)                         COMMENT '类型:剧本杀/密室',
    capacity    INTEGER      NOT NULL               COMMENT '容纳人数',
    status      VARCHAR(10)  DEFAULT '可用'          COMMENT '状态:可用/维护中',
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 5. 剧本/密室主题表
-- ============================================================
CREATE TABLE script (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title        VARCHAR(100) NOT NULL              COMMENT '剧本名',
    script_type  VARCHAR(20)                        COMMENT '类型:推理/情感/恐怖/密室',
    player_count VARCHAR(20)                        COMMENT '人数:如6-8人',
    difficulty   VARCHAR(10)                        COMMENT '难度:简单/中等/困难',
    duration     INTEGER                            COMMENT '时长(分钟)',
    price        REAL         DEFAULT 0.0           COMMENT '单价',
    created_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 6. 游戏场次表
-- ============================================================
CREATE TABLE session (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    script_id    INTEGER      REFERENCES script(id)  COMMENT '剧本ID',
    room_id      INTEGER      REFERENCES room(id)    COMMENT '房间ID',
    host_id      INTEGER      REFERENCES host(id)    COMMENT 'DM ID',
    start_time   DATETIME                             COMMENT '开场时间',
    end_time     DATETIME                             COMMENT '结束时间',
    status       VARCHAR(20)  DEFAULT '待开场'        COMMENT '状态:待开场/进行中/已结束',
    player_count INTEGER      DEFAULT 0              COMMENT '实际人数',
    created_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at   DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 7. 预约表
-- ============================================================
CREATE TABLE booking (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id  INTEGER      REFERENCES session(id)  COMMENT '场次ID',
    player_id   INTEGER      REFERENCES player(id)   COMMENT '玩家ID',
    member_id   INTEGER      REFERENCES member(id)   COMMENT '会员ID',
    team_id     INTEGER      REFERENCES team(id)     COMMENT '拼车队伍ID',
    player_name VARCHAR(50)                          COMMENT '预约人姓名',
    phone       VARCHAR(20)                          COMMENT '联系电话',
    player_num  INTEGER      DEFAULT 1               COMMENT '预约人数',
    status      VARCHAR(20)  DEFAULT '已预约'        COMMENT '状态:已预约/已到场/已取消',
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 8. 拼车队伍表
-- ============================================================
CREATE TABLE team (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id  INTEGER      REFERENCES session(id)  COMMENT '场次ID',
    leader_name VARCHAR(50)                          COMMENT '队长姓名',
    target_num  INTEGER                             COMMENT '目标人数',
    current_num INTEGER      DEFAULT 0              COMMENT '当前人数',
    status      VARCHAR(20)  DEFAULT '招募中'        COMMENT '状态:招募中/已满员/已结束',
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at  DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 9. 排班表
-- ============================================================
CREATE TABLE schedule (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    host_id    INTEGER      REFERENCES host(id)     COMMENT 'DM ID',
    room_id    INTEGER      REFERENCES room(id)     COMMENT '房间ID',
    work_date  DATE                                COMMENT '排班日期',
    shift      VARCHAR(20)                         COMMENT '班次:早班/午班/晚班',
    status     VARCHAR(20)  DEFAULT '已排班'        COMMENT '状态:已排班/已签到/已完成',
    created_at DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 10. 评价表
-- ============================================================
CREATE TABLE review (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id    INTEGER      REFERENCES session(id) COMMENT '场次ID',
    reviewer_name VARCHAR(50)                          COMMENT '评价人',
    rating        INTEGER                             COMMENT '评分1-5',
    content       TEXT                                COMMENT '评价内容',
    created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 11. 道具库存表
-- ============================================================
CREATE TABLE inventory (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    script_id  INTEGER      REFERENCES script(id)   COMMENT '剧本ID',
    item_name  VARCHAR(100)                         COMMENT '道具名称',
    quantity   INTEGER      DEFAULT 1               COMMENT '数量',
    status     VARCHAR(20)  DEFAULT '正常'           COMMENT '状态:正常/损坏/缺失',
    created_at DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 12. 结算表
-- ============================================================
CREATE TABLE settlement (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id    INTEGER      REFERENCES session(id) COMMENT '场次ID',
    total_amount  REAL         DEFAULT 0.0            COMMENT '总金额',
    discount      REAL         DEFAULT 0.0            COMMENT '折扣金额',
    actual_amount REAL         DEFAULT 0.0            COMMENT '实付金额',
    pay_method    VARCHAR(20)                          COMMENT '支付方式:现金/微信/支付宝/会员余额',
    points_earned INTEGER      DEFAULT 0              COMMENT '获得积分',
    note          VARCHAR(200)                         COMMENT '备注',
    created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 13. 积分流水表
-- ============================================================
CREATE TABLE point (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    member_id      INTEGER      REFERENCES member(id) COMMENT '会员ID',
    change_amount  INTEGER                             COMMENT '积分变动(正=获得,负=消耗)',
    reason         VARCHAR(100)                        COMMENT '原因:消费获得/签到/兑换/手动调整',
    balance_after  INTEGER                             COMMENT '变动后余额',
    created_at     DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at     DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 14. 日营收统计表
-- ============================================================
CREATE TABLE statistics (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    stat_date     DATE                                COMMENT '统计日期',
    session_count INTEGER      DEFAULT 0              COMMENT '开场场次',
    player_count  INTEGER      DEFAULT 0              COMMENT '接待人数',
    total_revenue REAL         DEFAULT 0.0            COMMENT '总营收',
    avg_per_player REAL        DEFAULT 0.0            COMMENT '人均消费',
    created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at    DATETIME     DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间'
);

-- ============================================================
-- 索引（提升常用查询性能）
-- ============================================================
CREATE INDEX idx_player_phone     ON player(phone);
CREATE INDEX idx_member_phone     ON member(phone);
CREATE INDEX idx_host_status      ON host(status);
CREATE INDEX idx_room_status      ON room(status);
CREATE INDEX idx_session_status   ON session(status);
CREATE INDEX idx_session_script   ON session(script_id);
CREATE INDEX idx_session_room     ON session(room_id);
CREATE INDEX idx_session_host     ON session(host_id);
CREATE INDEX idx_booking_session  ON booking(session_id);
CREATE INDEX idx_booking_player   ON booking(player_id);
CREATE INDEX idx_team_session     ON team(session_id);
CREATE INDEX idx_schedule_host    ON schedule(host_id);
CREATE INDEX idx_schedule_date    ON schedule(work_date);
CREATE INDEX idx_review_session   ON review(session_id);
CREATE INDEX idx_inventory_script ON inventory(script_id);
CREATE INDEX idx_settlement_session ON settlement(session_id);
CREATE INDEX idx_point_member     ON point(member_id);
CREATE INDEX idx_statistics_date  ON statistics(stat_date);
