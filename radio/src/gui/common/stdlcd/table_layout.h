// Modified by Norinco-Type95 on 2026-12-17 for the Q X7 Simplified Chinese UI (GPL-2.0-only).
// OpenTX Q X7 CN - keep dense table rows aligned with LCD pages (GPLv2).
#pragma once
#if defined(X7_CN) && !defined(BOOT)
  #define CN_TABLE CnMenuLayout cnLayout(true)
  #define CN_LIST_ROWS (LCD_LINES - 2)
  #define CN_LIST_Y(i) (2 * FH + (i) * FH)
  #define CN_HEAD_Y 2
  #define CN_COPY_EDGE (CN_LIST_ROWS - 1)
#else
  #define CN_TABLE
  #define CN_LIST_ROWS NUM_BODY_LINES
  #define CN_LIST_Y(i) (MENU_HEADER_HEIGHT + 1 + (i) * FH)
  #define CN_HEAD_Y 0
  #define CN_COPY_EDGE 6
#endif
