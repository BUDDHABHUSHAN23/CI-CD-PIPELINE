/\*

- File Name: Readme.md
- Description:
- Project:
- Author: BUDDHABHUSHAN WAGHMARE
- Email: <buddhabhushan.waghmare.2322@gmail.com>
- Created Date: 2026-07-26
- Last Modified: 2026-07-26 16:39:51
- Version: 1.0.0
- ***
- Copyright (c) 2026 Buddhabhushan Waghmare. All rights reserved.
  \*/

cd app
pip install -r requirements.txt
pytest
uvicorn main:app --reload
