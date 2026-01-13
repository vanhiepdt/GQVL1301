import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Card, Descriptions, Button, Tag, Table, message, Spin, Space, Modal, Popconfirm } from 'antd';
import { ArrowLeftOutlined, FileTextOutlined, FilePdfOutlined, FileWordOutlined, EyeOutlined, DownloadOutlined, EditOutlined, DeleteOutlined, CheckCircleOutlined, CloseCircleOutlined } from '@ant-design/icons';
import { contractAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';

const ContractDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const { user } = useAuth();
  const [contract, setContract] = useState(null);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);

  useEffect(() => {
    fetchContract();
  }, [id]);

  const fetchContract = async () => {
    setLoading(true);
    try {
      const response = await contractAPI.get(id);
      setContract(response.data);
    } catch (error) {
      message.error('Không thể tải thông tin hợp đồng');
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async () => {
    setActionLoading(true);
    try {
      await contractAPI.approve(id);
      message.success('Đã duyệt hợp đồng thành công!');
      fetchContract();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể duyệt hợp đồng');
    } finally {
      setActionLoading(false);
    }
  };

  const handleReject = async () => {
    setActionLoading(true);
    try {
      await contractAPI.reject(id);
      message.success('Đã từ chối hợp đồng!');
      fetchContract();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể từ chối hợp đồng');
    } finally {
      setActionLoading(false);
    }
  };

  const handleDelete = async () => {
    setActionLoading(true);
    try {
      await contractAPI.delete(id);
      message.success('Đã xóa hợp đồng thành công!');
      navigate('/contracts');
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể xóa hợp đồng');
      setActionLoading(false);
    }
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <Spin size="large" />
      </div>
    );
  }

  if (!contract) {
    return <div>Không tìm thấy hợp đồng</div>;
  }

  const statusMap = {
    APPROVED: { color: 'success', text: 'Đã duyệt' },
    PENDING: { color: 'warning', text: 'Chờ duyệt' },
    REJECTED: { color: 'error', text: 'Từ chối' },
  };

  const status = statusMap[contract.status] || { color: 'default', text: contract.status };

  const scheduleColumns = [
    {
      title: 'Kỳ',
      dataIndex: 'period',
      key: 'period',
      align: 'center',
    },
    {
      title: 'Ngày trả',
      dataIndex: 'date',
      key: 'date',
      render: (date) => new Date(date).toLocaleDateString('vi-VN'),
    },
    {
      title: 'Số tiền (VNĐ)',
      dataIndex: 'amount',
      key: 'amount',
      render: (amount) => amount?.toLocaleString('vi-VN'),
      align: 'right',
    },
  ];

  return (
    <div>
      <Button
        icon={<ArrowLeftOutlined />}
        onClick={() => navigate('/contracts')}
        style={{ marginBottom: 16 }}
      >
        Quay lại
      </Button>

      <Card
        title={
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span>
              <FileTextOutlined /> Hợp đồng: {contract.full_contract_number}
            </span>
            <Space>
              <Tag color={status.color}>{status.text}</Tag>

              {/* Action buttons for admin */}
              {user?.role_name === 'ADMIN' && contract.status === 'PENDING' && (
                <>
                  <Button
                    type="primary"
                    icon={<CheckCircleOutlined />}
                    onClick={handleApprove}
                    loading={actionLoading}
                  >
                    Duyệt
                  </Button>
                  <Button
                    danger
                    icon={<CloseCircleOutlined />}
                    onClick={handleReject}
                    loading={actionLoading}
                  >
                    Từ chối
                  </Button>
                </>
              )}

              {/* Edit button */}
              {user?.role_name === 'ADMIN' && contract.status !== 'APPROVED' && (
                <Button
                  icon={<EditOutlined />}
                  onClick={() => navigate(`/contracts/${id}/edit`)}
                >
                  Sửa
                </Button>
              )}

              {/* Delete button - admin only */}
              {user?.role_name === 'ADMIN' && contract.status !== 'APPROVED' && (
                <Popconfirm
                  title="Xóa hợp đồng"
                  description="Bạn có chắc chắn muốn xóa hợp đồng này?"
                  onConfirm={handleDelete}
                  okText="Xóa"
                  cancelText="Hủy"
                  okButtonProps={{ danger: true, loading: actionLoading }}
                >
                  <Button
                    danger
                    icon={<DeleteOutlined />}
                  >
                    Xóa
                  </Button>
                </Popconfirm>
              )}

              {/* PDF/DOCX buttons - only show for APPROVED contracts */}
              {contract.status === 'APPROVED' && contract.pdf_url && (
                <Button
                  type="primary"
                  icon={<FilePdfOutlined />}
                  onClick={() => window.open(contract.pdf_url, '_blank')}
                >
                  Tải PDF
                </Button>
              )}
              {contract.status === 'APPROVED' && contract.docx_url && (
                <Button
                  type="default"
                  icon={<FileWordOutlined />}
                  onClick={() => window.open(contract.docx_url, '_blank')}
                >
                  Tải DOCX
                </Button>
              )}
            </Space>
          </div>
        }
      >
        {/* Thông tin Phòng giao dịch */}
        <Descriptions title="Thông tin Phòng giao dịch" bordered column={2}>
          <Descriptions.Item label="Tên phòng giao dịch" span={2}>
            {contract.branch_office_info.name}
          </Descriptions.Item>
          <Descriptions.Item label="Địa chỉ" span={2}>
            {contract.branch_office_info.address}
          </Descriptions.Item>
          <Descriptions.Item label="Số điện thoại">
            {contract.branch_office_info.phone}
          </Descriptions.Item>
          <Descriptions.Item label="Người đại diện">
            {contract.branch_office_info.representative_name}
          </Descriptions.Item>
          <Descriptions.Item label="Chức vụ">
            {contract.branch_office_info.representative_position}
          </Descriptions.Item>
          {contract.branch_office_info.has_authorization && contract.branch_office_info.authorization_number && (
            <Descriptions.Item label="Giấy ủy quyền">
              {contract.branch_office_info.authorization_number}
            </Descriptions.Item>
          )}
        </Descriptions>

        {/* Thông tin người vay */}
        <Descriptions title="Thông tin người vay" bordered column={2} style={{ marginTop: 24 }}>
          <Descriptions.Item label="Họ và tên">{contract.borrower_info.full_name}</Descriptions.Item>
          <Descriptions.Item label="Ngày sinh">
            {new Date(contract.borrower_info.date_of_birth).toLocaleDateString('vi-VN')}
          </Descriptions.Item>
          <Descriptions.Item label="Loại giấy tờ">
            {contract.borrower_info.id_card_type}
          </Descriptions.Item>
          <Descriptions.Item label="Số CMND/CCCD">
            {contract.borrower_info.id_card_number}
          </Descriptions.Item>
          <Descriptions.Item label="Ngày cấp">
            {new Date(contract.borrower_info.id_card_issue_date).toLocaleDateString('vi-VN')}
          </Descriptions.Item>
          <Descriptions.Item label="Nơi cấp">
            {contract.borrower_info.id_card_issue_place}
          </Descriptions.Item>
          <Descriptions.Item label="Số điện thoại">
            {contract.borrower_info.phone}
          </Descriptions.Item>
          <Descriptions.Item label="Loại cư trú">
            {contract.borrower_info.residence_type}
          </Descriptions.Item>
          <Descriptions.Item label="Địa chỉ hiện tại" span={2}>
            {contract.borrower_info.current_address}
          </Descriptions.Item>
        </Descriptions>

        {/* Thông tin địa điểm */}
        <Descriptions title="Thông tin địa điểm" bordered column={3} style={{ marginTop: 24 }}>
          <Descriptions.Item label="Tỉnh/TP">{contract.calculated_info.province_name}</Descriptions.Item>
          <Descriptions.Item label="Xã/Phường">{contract.calculated_info.commune_name}</Descriptions.Item>
          <Descriptions.Item label="Thôn/Bản">{contract.calculated_info.village_name}</Descriptions.Item>
        </Descriptions>

        {/* Thông tin khoản vay */}
        <Descriptions title="Thông tin khoản vay" bordered column={2} style={{ marginTop: 24 }}>
          <Descriptions.Item label="Số tiền vay">
            {contract.loan_info.amount?.toLocaleString('vi-VN')} VNĐ
          </Descriptions.Item>
          <Descriptions.Item label="Bằng chữ">
            {contract.loan_info.amount_in_words}
          </Descriptions.Item>
          <Descriptions.Item label="Thời hạn vay">
            {contract.loan_info.term_months} tháng
          </Descriptions.Item>
          <Descriptions.Item label="Kỳ hạn trả nợ gốc">
            {contract.loan_info.repayment_period_months} tháng/kỳ
          </Descriptions.Item>
          <Descriptions.Item label="Lãi suất">
            {(contract.loan_info.annual_interest_rate * 100).toFixed(4)}% / năm
          </Descriptions.Item>
          <Descriptions.Item label="Lãi hàng tháng">
            {contract.calculated_info.monthly_interest?.toLocaleString('vi-VN')} VNĐ
          </Descriptions.Item>
          <Descriptions.Item label="Ngày giải ngân">
            {new Date(contract.loan_info.disbursement_date).toLocaleDateString('vi-VN')}
          </Descriptions.Item>
          <Descriptions.Item label="Hạn trả nợ cuối cùng">
            {new Date(contract.loan_info.final_repayment_date).toLocaleDateString('vi-VN')}
          </Descriptions.Item>
          <Descriptions.Item label="Mục đích vay" span={2}>
            {contract.loan_info.purpose}
          </Descriptions.Item>
          <Descriptions.Item label="Số người tạo việc làm">
            {contract.loan_info.employees_created}
          </Descriptions.Item>
        </Descriptions>

        <Card title="Lịch trả nợ gốc" style={{ marginTop: 24 }}>
          <Table
            columns={scheduleColumns}
            dataSource={contract.calculated_info.principal_repayment_schedule}
            rowKey="period"
            pagination={false}
          />
        </Card>
      </Card>
    </div>
  );
};

export default ContractDetail;

