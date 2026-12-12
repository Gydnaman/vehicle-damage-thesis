_base_ = [
    '../_base_/models/mask_rcnn_r50_fpn.py',
    '../_base_/datasets/coco_detection.py',
    '../_base_/schedules/schedule_1x.py', '../_base_/default_runtime.py'
]

model = dict(
    backbone=dict(
        type='ResNet_CBAM',  # 已经自定义了 ResNet_CBAM 的类型
        depth=50,  # ResNet-50
        norm_cfg=dict(type='BN', requires_grad=True),
        style='pytorch',
        with_cp=True,  # 使用 checkpoint 节省显存
        dcn=dict(type='DCN', deform_groups=1, fallback_on_stride=False),  # DCN 配置
        stage_with_dcn=(True, True, True, True),  # DCN 应用于 C3-C5
    ),
    neck=dict(
        type='FPN',
        in_channels=[256, 512, 1024, 2048],
        out_channels=256,
        num_outs=5
    ),
    roi_head=dict(
        type='StandardRoIHead',
        bbox_head=dict(
            type='Shared4Conv1FCBBoxHead',
            in_channels=256,
            fc_out_channels=1024,
            roi_feat_size=7,
            num_classes=80,
            bbox_coder=dict(
                type='DeltaXYWHBBoxCoder',
                target_means=[0., 0., 0., 0.],
                target_stds=[0.1, 0.1, 0.2, 0.2]),
            reg_class_agnostic=False,
            loss_cls=dict(
                type='CrossEntropyLoss', use_sigmoid=False, loss_weight=1.0),
            loss_bbox=dict(type='L1Loss', loss_weight=1.0)),
    )
)
