#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File   : param_clearing_tab.py
@Desc   : 全参数质控独立选项卡
"""

from javax.swing import JPanel, JCheckBox, JLabel, JTextField, GroupLayout, BorderFactory
from java.awt import Color
from localization.language_manager import get_text

class ParamClearingTab():
    def __init__(self, extender):
        self._extender = extender

    def draw(self):
        """ 初始化全参数质控选项卡面板 """
        self._extender.paramClearingPnl = JPanel()
        
        # 主面板边框
        self._extender.paramClearingPnl.setBorder(BorderFactory.createTitledBorder(
            BorderFactory.createLineBorder(Color(120, 120, 120)), 
            get_text("param_clearing", "Param Clearing")))

        # 复选框
        self._extender.paramClearingCheckbox = JCheckBox(get_text("param_clearing", "Param Clearing (Traversal Empty)"))
        self._extender.paramClearingCheckbox.setSelected(False)

        # 新增 JSON 和 Form 勾选框
        self._extender.supportJsonCheckbox = JCheckBox(get_text("support_json", "Support JSON"))
        self._extender.supportJsonCheckbox.setSelected(True)
        
        self._extender.supportFormCheckbox = JCheckBox(get_text("support_form", "Support Form"))
        self._extender.supportFormCheckbox.setSelected(True)

        # 新增参数遍历赋值修改功能
        self._extender.paramValueModCheckbox = JCheckBox(get_text("param_value_modification", "Param Value Modification"))
        self._extender.paramValueModCheckbox.setSelected(False)

        self._extender.paramValuesLabel = JLabel(get_text("param_values_to_test", "Values to Test (Comma separated):"))
        self._extender.paramValuesField = JTextField("0,1", 30)

        # 新增 AI 分析勾选框
        self._extender.enableAiForClearingCheckbox = JCheckBox(get_text("enable_ai_for_clearing", "Enable AI Analysis for Clearing/Mod Requests"))
        self._extender.enableAiForClearingCheckbox.setSelected(False)

        # 新增响应长度判断勾选框
        self._extender.enableLenCheckForClearingCheckbox = JCheckBox(get_text("enable_len_check_for_clearing", "Judge Bypass by Length Difference (Clearing/Mod)"))
        self._extender.enableLenCheckForClearingCheckbox.setSelected(True)

        # 新增长度变化阈值
        self._extender.lenDiffThresholdLabel = JLabel(get_text("len_diff_threshold", "Len Diff Threshold (Bytes, risk if exceeds):"))
        self._extender.lenDiffThresholdField = JTextField("1", 10)

        # 黑名单标签和输入框
        self._extender.paramBlacklistLabel = JLabel(get_text("param_blacklist", "Param Blacklist (Comma separated):"))
        self._extender.paramBlacklistField = JTextField("timestamp,ts,t,msgId,requestId", 30)

        # 布局管理
        layout = GroupLayout(self._extender.paramClearingPnl)
        self._extender.paramClearingPnl.setLayout(layout)
        layout.setAutoCreateGaps(True)
        layout.setAutoCreateContainerGaps(True)

        layout.setHorizontalGroup(layout.createParallelGroup()
            .addComponent(self._extender.paramClearingCheckbox)
            .addGroup(layout.createSequentialGroup()
                .addComponent(self._extender.supportJsonCheckbox)
                .addComponent(self._extender.supportFormCheckbox)
            )
            .addComponent(self._extender.paramValueModCheckbox)
            .addComponent(self._extender.paramValuesLabel)
            .addComponent(self._extender.paramValuesField, GroupLayout.PREFERRED_SIZE, 400, GroupLayout.PREFERRED_SIZE)
            .addComponent(self._extender.enableAiForClearingCheckbox)
            .addComponent(self._extender.enableLenCheckForClearingCheckbox)
            .addComponent(self._extender.lenDiffThresholdLabel)
            .addComponent(self._extender.lenDiffThresholdField, GroupLayout.PREFERRED_SIZE, 100, GroupLayout.PREFERRED_SIZE)
            .addComponent(self._extender.paramBlacklistLabel)
            .addComponent(self._extender.paramBlacklistField, GroupLayout.PREFERRED_SIZE, 400, GroupLayout.PREFERRED_SIZE)
        )
        layout.setVerticalGroup(layout.createSequentialGroup()
            .addComponent(self._extender.paramClearingCheckbox)
            .addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE)
                .addComponent(self._extender.supportJsonCheckbox)
                .addComponent(self._extender.supportFormCheckbox)
            )
            .addGap(10)
            .addComponent(self._extender.paramValueModCheckbox)
            .addComponent(self._extender.paramValuesLabel)
            .addComponent(self._extender.paramValuesField, GroupLayout.PREFERRED_SIZE, 30, GroupLayout.PREFERRED_SIZE)
            .addGap(10)
            .addComponent(self._extender.enableAiForClearingCheckbox)
            .addGap(10)
            .addComponent(self._extender.enableLenCheckForClearingCheckbox)
            .addComponent(self._extender.lenDiffThresholdLabel)
            .addComponent(self._extender.lenDiffThresholdField, GroupLayout.PREFERRED_SIZE, 30, GroupLayout.PREFERRED_SIZE)
            .addGap(10)
            .addComponent(self._extender.paramBlacklistLabel)
            .addComponent(self._extender.paramBlacklistField, GroupLayout.PREFERRED_SIZE, 30, GroupLayout.PREFERRED_SIZE)
        )
        
        return self._extender.paramClearingPnl
