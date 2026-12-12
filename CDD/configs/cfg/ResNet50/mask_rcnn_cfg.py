
_base_ = '/root/autodl-nas/code/ODIS/CarDD_detection/configs/mask_rcnn/mask_rcnn_r50_fpn_coco.py'

lr_config = dict(
    policy='step',  # 调度策略类型（step表示分段式）
    step=[16, 22],  # 指定下降学习率的epoch
    gamma=0.1,  # 学习率下降比例
    warmup='linear',  # 预热（warmup）策略
    warmup_iters=500,  # 预热的迭代次数
    warmup_ratio=0.001  # 初始学习率相对主学习率的比例
)
runner = dict(type='EpochBasedRunner', max_epochs=24)
checkpoint_config = dict(create_symlink=False)
# We also need to change the num_classes in head to match the dataset's annotation

model = dict(
    roi_head=dict(
        bbox_head=dict(num_classes=n_classes,
                       type='Shared2FCBBoxHead',
                       loss_cls=dict(
                           type='FocalLoss',
                           use_sigmoid=True,
                           gamma=2.0,
                           alpha=0.25  # 调整类别权重
                       )
                       ),
        mask_head=dict(num_classes=6)))

# Modify dataset related settings
dataset_type = 'COCODataset'
classes = ('dent', 'scratch', 'crack', 'glass shatter', 'lamp broken', 'tire flat')
data = dict(
    samples_per_gpu=8,  # batch size
    workers_per_gpu=2,
    train=dict(
        img_prefix='/root/autodl-fs/data/CarDD_COCO/train2017/',
        classes=classes,
        ann_file='/root/autodl-fs/data/CarDD_COCO/annotations/instances_train2017.json'),
    val=dict(
        img_prefix='/root/autodl-fs/data/CarDD_COCO/val2017/',
        classes=classes,
        ann_file='/root/autodl-fs/data/CarDD_COCO/annotations/instances_val2017.json'),
    test=dict(
        img_prefix='/root/autodl-fs/data/CarDD_COCO/test2017/',
        classes=classes,
        ann_file='/root/autodl-fs/data/CarDD_COCO/annotations/instances_test2017.json'))
# 优化器配置
optimizer = dict(
    type='SGD',
    lr=0.005,                   # 初始学习率
    momentum=0.9,
    weight_decay=0.0001,
)
evaluation = dict(interval=6)
checkpoint_config = dict(create_symlink=False, interval=6)
log_config = dict(interval=100)

# We can use the pre-trained Mask RCNN model to obtain higher performance
# load_from = '/root/autodl-nas/model/pretrained/mask_rcnn_r50_fpn_1x_coco_20200205-d4b0c5d6.pth'
#load_from = '/root/autodl-nas/model/pretrained/mask_rcnn_r50_fpn_2x_coco_bbox_mAP-0.392__segm_mAP-0.354_20200505_003907-3e542a40.pth'
# load_from = '/root/autodl-nas/model/pretrained/mask_rcnn_r101_fpn_1x_coco_20200204-1efe0ed5.pth'
# load_from = '/root/autodl-nas/model/pretrained/mask_rcnn_r101_fpn_2x_coco_bbox_mAP-0.408__segm_mAP-0.366_20200505_071027-14b391c7.pth'
