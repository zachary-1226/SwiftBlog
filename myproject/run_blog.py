#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run services."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
    
    # Output user-defined personalized log when starting server
    if len(sys.argv) > 1 and sys.argv[1] == "runserver":
        print("Zachary 的本地服务已启动，一切正常...")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import components."
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
