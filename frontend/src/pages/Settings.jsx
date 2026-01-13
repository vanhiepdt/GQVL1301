import React, { useState, useEffect } from 'react';
import { Card, Form, InputNumber, Button, message, Spin, Alert } from 'antd';
import { SaveOutlined } from '@ant-design/icons';
import { settingsAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';

const Settings = () => {
  const { user } = useAuth();
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [currentValue, setCurrentValue] = useState(null);

  const isAdmin = user?.role_name === 'ADMIN';

  // Fetch current setting
  const fetchSetting = async () => {
    setLoading(true);
    try {
      const response = await settingsAPI.get('days_before_disbursement');
      const value = parseInt(response.data.value);
      setCurrentValue(value);
      form.setFieldsValue({ days_before_disbursement: value });
    } catch (error) {
      message.error('Không thể tải cấu hình');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSetting();
  }, []);

  // Handle form submit
  const handleSubmit = async (values) => {
    if (!isAdmin) {
      message.error('Chỉ Admin mới có quyền cập nhật cấu hình');
      return;
    }

    setSaving(true);
    try {
      await settingsAPI.update('days_before_disbursement', values.days_before_disbursement.toString());
      message.success('Cập nhật cấu hình thành công');
      setCurrentValue(values.days_before_disbursement);
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể cập nhật cấu hình');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div style={{ padding: '24px', textAlign: 'center' }}>
        <Spin size="large" />
      </div>
    );
  }

  return (
    <div style={{ padding: '24px' }}>
      <Card title="Cấu hình hệ thống" style={{ maxWidth: 800 }}>
        {!isAdmin && (
          <Alert
            message="Chỉ Admin mới có quyền cập nhật cấu hình"
            type="warning"
            showIcon
            style={{ marginBottom: 24 }}
          />
        )}

        <Form
          form={form}
          layout="vertical"
          onFinish={handleSubmit}
          disabled={!isAdmin}
        >
          <Form.Item
            name="days_before_disbursement"
            label="Số ngày trước ngày giải ngân để tính ngày hợp đồng mặc định"
            rules={[
              { required: true, message: 'Vui lòng nhập số ngày' },
              { type: 'number', min: 0, max: 30, message: 'Số ngày phải từ 0 đến 30' }
            ]}
            extra="Khi tạo hợp đồng mới, ngày hợp đồng mặc định sẽ được tính bằng: Ngày giải ngân - Số ngày này"
          >
            <InputNumber
              placeholder="VD: 3"
              style={{ width: '100%' }}
              min={0}
              max={30}
              addonAfter="ngày"
            />
          </Form.Item>

          <Form.Item>
            <Button
              type="primary"
              htmlType="submit"
              icon={<SaveOutlined />}
              loading={saving}
              disabled={!isAdmin}
            >
              Lưu cấu hình
            </Button>
          </Form.Item>
        </Form>

        {currentValue !== null && (
          <Alert
            message="Cấu hình hiện tại"
            description={`Ngày hợp đồng mặc định = Ngày giải ngân - ${currentValue} ngày`}
            type="info"
            showIcon
            style={{ marginTop: 24 }}
          />
        )}
      </Card>
    </div>
  );
};

export default Settings;

