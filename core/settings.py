from dataclasses import dataclass, field

@dataclass
class SourceModel:
    backup_database: bool = False
    database_type: int = 0

    address: str = "localhost"
    port: int = 3306
    user_name: str = "user"
    user_password = "12345678"
    database: str = "database"

    custom_command: bool = False
    backup_command: str = ""
    recover_command: str = ""

    backup_folder: bool = True
    target_path: str = ""

@dataclass
class ScheduleModel:
    pass

@dataclass
class Settings:
    source: SourceModel = field(default_factory=SourceModel())
    schedule: ScheduleModel = field(default_factory=ScheduleModel())