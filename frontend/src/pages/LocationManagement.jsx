import React, { useState, useEffect } from 'react';
import { Card, Tabs, Table, Button, Modal, Form, Input, InputNumber, Select, message, Popconfirm, Space, Checkbox } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, MinusCircleOutlined } from '@ant-design/icons';
import { masterDataAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';

const { TabPane } = Tabs;

const LocationManagement = () => {
  const { user } = useAuth();
  const [activeTab, setActiveTab] = useState('provinces');

  // Provinces
  const [provinces, setProvinces] = useState([]);
  const [provincesLoading, setProvincesLoading] = useState(false);
  const [provinceModalVisible, setProvinceModalVisible] = useState(false);
  const [provinceForm] = Form.useForm();
  const [editingProvince, setEditingProvince] = useState(null);

  // Branch Offices
  const [branchOffices, setBranchOffices] = useState([]);
  const [branchOfficesLoading, setBranchOfficesLoading] = useState(false);
  const [branchOfficeModalVisible, setBranchOfficeModalVisible] = useState(false);
  const [branchOfficeForm] = Form.useForm();
  const [editingBranchOffice, setEditingBranchOffice] = useState(null);

  // Communes
  const [communes, setCommunes] = useState([]);
  const [communesLoading, setCommunesLoading] = useState(false);
  const [communeModalVisible, setCommuneModalVisible] = useState(false);
  const [communeForm] = Form.useForm();
  const [editingCommune, setEditingCommune] = useState(null);

  // Villages
  const [villages, setVillages] = useState([]);
  const [villagesLoading, setVillagesLoading] = useState(false);
  const [villageModalVisible, setVillageModalVisible] = useState(false);
  const [villageForm] = Form.useForm();
  const [editingVillage, setEditingVillage] = useState(null);

  const isAdmin = user?.role_name === 'ADMIN';

  // Fetch functions
  const fetchProvinces = async () => {
    setProvincesLoading(true);
    try {
      const response = await masterDataAPI.getProvinces();
      setProvinces(response.data);
    } catch (error) {
      message.error('Không thể tải danh sách tỉnh/thành phố');
    } finally {
      setProvincesLoading(false);
    }
  };

  const fetchAllBranchOffices = async () => {
    setBranchOfficesLoading(true);
    try {
      const response = await masterDataAPI.getProvinces();
      const allProvinces = response.data;
      let allBranchOffices = [];
      for (const province of allProvinces) {
        const boResponse = await masterDataAPI.getBranchOffices(province.id);
        const branchOfficesWithProvince = boResponse.data.map(bo => ({
          ...bo,
          province_name: province.name
        }));
        allBranchOffices = [...allBranchOffices, ...branchOfficesWithProvince];
      }
      setBranchOffices(allBranchOffices);
    } catch (error) {
      message.error('Không thể tải danh sách phòng giao dịch');
    } finally {
      setBranchOfficesLoading(false);
    }
  };

  const fetchAllCommunes = async () => {
    setCommunesLoading(true);
    try {
      const response = await masterDataAPI.getProvinces();
      const allProvinces = response.data;
      let allCommunes = [];
      for (const province of allProvinces) {
        const boResponse = await masterDataAPI.getBranchOffices(province.id);
        for (const branchOffice of boResponse.data) {
          const communeResponse = await masterDataAPI.getCommunes(branchOffice.id);
          const communesWithInfo = communeResponse.data.map(c => ({
            ...c,
            branch_office_name: branchOffice.name,
            province_name: province.name
          }));
          allCommunes = [...allCommunes, ...communesWithInfo];
        }
      }
      setCommunes(allCommunes);
    } catch (error) {
      message.error('Không thể tải danh sách xã/phường');
    } finally {
      setCommunesLoading(false);
    }
  };

  const fetchAllVillages = async () => {
    setVillagesLoading(true);
    try {
      const response = await masterDataAPI.getProvinces();
      const allProvinces = response.data;
      let allVillages = [];
      for (const province of allProvinces) {
        const boResponse = await masterDataAPI.getBranchOffices(province.id);
        for (const branchOffice of boResponse.data) {
          const communeResponse = await masterDataAPI.getCommunes(branchOffice.id);
          for (const commune of communeResponse.data) {
            const villageResponse = await masterDataAPI.getVillages(commune.id);
            const villagesWithInfo = villageResponse.data.map(v => ({
              ...v,
              commune_name: commune.name,
              branch_office_name: branchOffice.name,
              province_name: province.name
            }));
            allVillages = [...allVillages, ...villagesWithInfo];
          }
        }
      }
      setVillages(allVillages);
    } catch (error) {
      message.error('Không thể tải danh sách thôn/bản');
    } finally {
      setVillagesLoading(false);
    }
  };

  useEffect(() => {
    fetchProvinces();
    fetchAllBranchOffices();
    fetchAllCommunes();
    fetchAllVillages();
  }, []);

  // ==================== PROVINCE HANDLERS ====================
  const handleAddProvince = () => {
    setEditingProvince(null);
    provinceForm.resetFields();
    setProvinceModalVisible(true);
  };

  const handleEditProvince = (province) => {
    setEditingProvince(province);
    provinceForm.setFieldsValue(province);
    setProvinceModalVisible(true);
  };

  const handleDeleteProvince = async (id) => {
    try {
      await masterDataAPI.deleteProvince(id);
      message.success('Xóa tỉnh/thành phố thành công');
      fetchProvinces();
      fetchAllBranchOffices();
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể xóa tỉnh/thành phố');
    }
  };

  const handleProvinceSubmit = async (values) => {
    try {
      if (editingProvince) {
        await masterDataAPI.updateProvince(editingProvince.id, values);
        message.success('Cập nhật tỉnh/thành phố thành công');
      } else {
        await masterDataAPI.createProvince(values);
        message.success('Thêm tỉnh/thành phố thành công');
      }
      setProvinceModalVisible(false);
      fetchProvinces();
      fetchAllBranchOffices();
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Có lỗi xảy ra');
    }
  };

  // ==================== BRANCH OFFICE HANDLERS ====================
  const handleAddBranchOffice = () => {
    setEditingBranchOffice(null);
    branchOfficeForm.resetFields();
    branchOfficeForm.setFieldsValue({ representatives: [] });
    setBranchOfficeModalVisible(true);
  };

  const handleEditBranchOffice = (branchOffice) => {
    setEditingBranchOffice(branchOffice);

    // Ensure all representatives have is_default field
    const representatives = (branchOffice.representatives || []).map(rep => ({
      name: rep.name || '',
      position: rep.position || '',
      authorization_letter: rep.authorization_letter || '',
      is_default: rep.is_default || false
    }));

    branchOfficeForm.setFieldsValue({
      code: branchOffice.code,
      name: branchOffice.name,
      address: branchOffice.address,
      phone: branchOffice.phone,
      province_id: branchOffice.province_id,
      representatives: representatives
    });

    setBranchOfficeModalVisible(true);
  };

  const handleDeleteBranchOffice = async (id) => {
    try {
      await masterDataAPI.deleteBranchOffice(id);
      message.success('Xóa phòng giao dịch thành công');
      fetchAllBranchOffices();
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể xóa phòng giao dịch');
    }
  };

  const handleDefaultRepresentativeChange = (checkedIndex, checked) => {
    if (!checked) return; // Chỉ xử lý khi check, không xử lý khi uncheck

    // Khi chọn 1 người làm mặc định, bỏ chọn tất cả người khác
    const representatives = branchOfficeForm.getFieldValue('representatives') || [];
    representatives.forEach((_rep, index) => {
      if (index !== checkedIndex) {
        branchOfficeForm.setFieldValue(['representatives', index, 'is_default'], false);
      }
    });
  };

  const handleBranchOfficeSubmit = async (values) => {
    try {
      // Ensure only one representative is default
      if (values.representatives && values.representatives.length > 0) {
        const defaultCount = values.representatives.filter(r => r.is_default).length;
        if (defaultCount > 1) {
          message.warning('Chỉ được chọn 1 người đại diện mặc định');
          return;
        }
      }

      if (editingBranchOffice) {
        await masterDataAPI.updateBranchOffice(editingBranchOffice.id, values);
        message.success('Cập nhật phòng giao dịch thành công');
      } else {
        await masterDataAPI.createBranchOffice(values);
        message.success('Thêm phòng giao dịch thành công');
      }
      setBranchOfficeModalVisible(false);
      fetchAllBranchOffices();
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Có lỗi xảy ra');
    }
  };

  // ==================== COMMUNE HANDLERS ====================
  const handleAddCommune = () => {
    setEditingCommune(null);
    communeForm.resetFields();
    setCommuneModalVisible(true);
  };

  const handleEditCommune = (commune) => {
    setEditingCommune(commune);
    communeForm.setFieldsValue(commune);
    setCommuneModalVisible(true);
  };

  const handleDeleteCommune = async (id) => {
    try {
      await masterDataAPI.deleteCommune(id);
      message.success('Xóa xã/phường thành công');
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể xóa xã/phường');
    }
  };

  const handleCommuneSubmit = async (values) => {
    try {
      if (editingCommune) {
        await masterDataAPI.updateCommune(editingCommune.id, values);
        message.success('Cập nhật xã/phường thành công');
      } else {
        await masterDataAPI.createCommune(values);
        message.success('Thêm xã/phường thành công');
      }
      setCommuneModalVisible(false);
      fetchAllCommunes();
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Có lỗi xảy ra');
    }
  };

  // ==================== VILLAGE HANDLERS ====================
  const handleAddVillage = () => {
    setEditingVillage(null);
    villageForm.resetFields();
    setVillageModalVisible(true);
  };

  const handleEditVillage = (village) => {
    setEditingVillage(village);
    villageForm.setFieldsValue(village);
    setVillageModalVisible(true);
  };

  const handleDeleteVillage = async (id) => {
    try {
      await masterDataAPI.deleteVillage(id);
      message.success('Xóa thôn/bản thành công');
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Không thể xóa thôn/bản');
    }
  };

  const handleVillageSubmit = async (values) => {
    try {
      if (editingVillage) {
        await masterDataAPI.updateVillage(editingVillage.id, values);
        message.success('Cập nhật thôn/bản thành công');
      } else {
        await masterDataAPI.createVillage(values);
        message.success('Thêm thôn/bản thành công');
      }
      setVillageModalVisible(false);
      fetchAllVillages();
    } catch (error) {
      message.error(error.response?.data?.detail || 'Có lỗi xảy ra');
    }
  };

  // ==================== TABLE COLUMNS ====================
  const provinceColumns = [
    { title: 'Mã', dataIndex: 'code', key: 'code', width: 100 },
    { title: 'Tên tỉnh/thành phố', dataIndex: 'name', key: 'name' },
    {
      title: 'Thao tác',
      key: 'action',
      width: 150,
      render: (_, record) => isAdmin && (
        <Space>
          <Button icon={<EditOutlined />} onClick={() => handleEditProvince(record)} size="small" />
          <Popconfirm title="Bạn có chắc muốn xóa?" onConfirm={() => handleDeleteProvince(record.id)}>
            <Button icon={<DeleteOutlined />} danger size="small" />
          </Popconfirm>
        </Space>
      ),
    },
  ];

  const branchOfficeColumns = [
    { title: 'Mã', dataIndex: 'code', key: 'code', width: 100 },
    { title: 'Tên phòng giao dịch', dataIndex: 'name', key: 'name' },
    { title: 'Địa chỉ', dataIndex: 'address', key: 'address' },
    { title: 'Điện thoại', dataIndex: 'phone', key: 'phone', width: 120 },
    { title: 'Tỉnh/Thành phố', dataIndex: 'province_name', key: 'province_name', width: 150 },
    {
      title: 'Người đại diện',
      key: 'representatives',
      width: 100,
      render: (_, record) => record.representatives?.length || 0,
    },
    {
      title: 'Thao tác',
      key: 'action',
      width: 150,
      render: (_, record) => isAdmin && (
        <Space>
          <Button icon={<EditOutlined />} onClick={() => handleEditBranchOffice(record)} size="small" />
          <Popconfirm title="Bạn có chắc muốn xóa?" onConfirm={() => handleDeleteBranchOffice(record.id)}>
            <Button icon={<DeleteOutlined />} danger size="small" />
          </Popconfirm>
        </Space>
      ),
    },
  ];

  const communeColumns = [
    { title: 'Mã', dataIndex: 'code', key: 'code', width: 100 },
    { title: 'Tên xã/phường', dataIndex: 'name', key: 'name' },
    { title: 'Phòng giao dịch', dataIndex: 'branch_office_name', key: 'branch_office_name', width: 200 },
    { title: 'Tỉnh/Thành phố', dataIndex: 'province_name', key: 'province_name', width: 150 },
    {
      title: 'Thao tác',
      key: 'action',
      width: 150,
      render: (_, record) => isAdmin && (
        <Space>
          <Button icon={<EditOutlined />} onClick={() => handleEditCommune(record)} size="small" />
          <Popconfirm title="Bạn có chắc muốn xóa?" onConfirm={() => handleDeleteCommune(record.id)}>
            <Button icon={<DeleteOutlined />} danger size="small" />
          </Popconfirm>
        </Space>
      ),
    },
  ];

  const villageColumns = [
    { title: 'Mã', dataIndex: 'code', key: 'code', width: 100 },
    { title: 'Tên thôn/bản', dataIndex: 'name', key: 'name' },
    { title: 'Ngày giải ngân', dataIndex: 'disbursement_day', key: 'disbursement_day', width: 120 },
    { title: 'Xã/Phường', dataIndex: 'commune_name', key: 'commune_name', width: 150 },
    { title: 'Phòng giao dịch', dataIndex: 'branch_office_name', key: 'branch_office_name', width: 150 },
    { title: 'Tỉnh/Thành phố', dataIndex: 'province_name', key: 'province_name', width: 150 },
    {
      title: 'Thao tác',
      key: 'action',
      width: 150,
      render: (_, record) => isAdmin && (
        <Space>
          <Button icon={<EditOutlined />} onClick={() => handleEditVillage(record)} size="small" />
          <Popconfirm title="Bạn có chắc muốn xóa?" onConfirm={() => handleDeleteVillage(record.id)}>
            <Button icon={<DeleteOutlined />} danger size="small" />
          </Popconfirm>
        </Space>
      ),
    },
  ];

  // ==================== RENDER ====================
  return (
    <div style={{ padding: '24px' }}>
      <Card title="Quản lý Địa điểm">
        <Tabs activeKey={activeTab} onChange={setActiveTab}>
          {/* TAB 1: PROVINCES */}
          <TabPane tab="Tỉnh/Thành phố" key="provinces">
            {isAdmin && (
              <Button
                type="primary"
                icon={<PlusOutlined />}
                onClick={handleAddProvince}
                style={{ marginBottom: 16 }}
              >
                Thêm tỉnh/thành phố
              </Button>
            )}
            <Table
              columns={provinceColumns}
              dataSource={provinces}
              loading={provincesLoading}
              rowKey="id"
              pagination={{ pageSize: 10 }}
            />
          </TabPane>

          {/* TAB 2: BRANCH OFFICES */}
          <TabPane tab="Phòng giao dịch" key="branchOffices">
            {isAdmin && (
              <Button
                type="primary"
                icon={<PlusOutlined />}
                onClick={handleAddBranchOffice}
                style={{ marginBottom: 16 }}
              >
                Thêm phòng giao dịch
              </Button>
            )}
            <Table
              columns={branchOfficeColumns}
              dataSource={branchOffices}
              loading={branchOfficesLoading}
              rowKey="id"
              pagination={{ pageSize: 10 }}
            />
          </TabPane>

          {/* TAB 3: COMMUNES */}
          <TabPane tab="Xã/Phường" key="communes">
            {isAdmin && (
              <Button
                type="primary"
                icon={<PlusOutlined />}
                onClick={handleAddCommune}
                style={{ marginBottom: 16 }}
              >
                Thêm xã/phường
              </Button>
            )}
            <Table
              columns={communeColumns}
              dataSource={communes}
              loading={communesLoading}
              rowKey="id"
              pagination={{ pageSize: 10 }}
            />
          </TabPane>

          {/* TAB 4: VILLAGES */}
          <TabPane tab="Thôn/Bản" key="villages">
            {isAdmin && (
              <Button
                type="primary"
                icon={<PlusOutlined />}
                onClick={handleAddVillage}
                style={{ marginBottom: 16 }}
              >
                Thêm thôn/bản
              </Button>
            )}
            <Table
              columns={villageColumns}
              dataSource={villages}
              loading={villagesLoading}
              rowKey="id"
              pagination={{ pageSize: 10 }}
            />
          </TabPane>
        </Tabs>
      </Card>

      {/* PROVINCE MODAL */}
      <Modal
        title={editingProvince ? 'Sửa tỉnh/thành phố' : 'Thêm tỉnh/thành phố'}
        open={provinceModalVisible}
        onCancel={() => setProvinceModalVisible(false)}
        onOk={() => provinceForm.submit()}
      >
        <Form form={provinceForm} onFinish={handleProvinceSubmit} layout="vertical">
          <Form.Item name="code" label="Mã" rules={[{ required: true, message: 'Vui lòng nhập mã' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="name" label="Tên tỉnh/thành phố" rules={[{ required: true, message: 'Vui lòng nhập tên' }]}>
            <Input />
          </Form.Item>
        </Form>
      </Modal>

      {/* BRANCH OFFICE MODAL */}
      <Modal
        title={editingBranchOffice ? 'Sửa phòng giao dịch' : 'Thêm phòng giao dịch'}
        open={branchOfficeModalVisible}
        onCancel={() => setBranchOfficeModalVisible(false)}
        onOk={() => branchOfficeForm.submit()}
        width={800}
      >
        <Form form={branchOfficeForm} onFinish={handleBranchOfficeSubmit} layout="vertical">
          <Form.Item name="code" label="Mã" rules={[{ required: true, message: 'Vui lòng nhập mã' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="name" label="Tên phòng giao dịch" rules={[{ required: true, message: 'Vui lòng nhập tên' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="address" label="Địa chỉ" rules={[{ required: true, message: 'Vui lòng nhập địa chỉ' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="phone" label="Điện thoại" rules={[{ required: true, message: 'Vui lòng nhập số điện thoại' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="province_id" label="Tỉnh/Thành phố" rules={[{ required: true, message: 'Vui lòng chọn tỉnh' }]}>
            <Select placeholder="Chọn tỉnh/thành phố">
              {provinces.map(p => (
                <Select.Option key={p.id} value={p.id}>{p.name}</Select.Option>
              ))}
            </Select>
          </Form.Item>

          <Form.List name="representatives">
            {(fields, { add, remove }) => (
              <>
                <div style={{ marginBottom: 8, fontWeight: 'bold' }}>Người đại diện:</div>
                {fields.map(({ key, name, ...restField }) => (
                  <div key={key} style={{ marginBottom: 16, padding: 16, border: '1px solid #d9d9d9', borderRadius: 4 }}>
                    <Form.Item
                      {...restField}
                      name={[name, 'name']}
                      label="Họ tên"
                      rules={[{ required: true, message: 'Vui lòng nhập họ tên' }]}
                    >
                      <Input />
                    </Form.Item>
                    <Form.Item
                      {...restField}
                      name={[name, 'position']}
                      label="Chức vụ"
                      rules={[{ required: true, message: 'Vui lòng nhập chức vụ' }]}
                    >
                      <Input />
                    </Form.Item>
                    <Form.Item
                      {...restField}
                      name={[name, 'authorization_letter']}
                      label="Giấy ủy quyền"
                    >
                      <Input />
                    </Form.Item>
                    <Form.Item
                      {...restField}
                      name={[name, 'is_default']}
                      valuePropName="checked"
                    >
                      <Checkbox onChange={(e) => {
                        handleDefaultRepresentativeChange(name, e.target.checked);
                      }}>Mặc định</Checkbox>
                    </Form.Item>
                    <Button type="dashed" onClick={() => remove(name)} block icon={<MinusCircleOutlined />}>
                      Xóa người đại diện
                    </Button>
                  </div>
                ))}
                <Button type="dashed" onClick={() => add()} block icon={<PlusOutlined />}>
                  Thêm người đại diện
                </Button>
              </>
            )}
          </Form.List>
        </Form>
      </Modal>

      {/* COMMUNE MODAL */}
      <Modal
        title={editingCommune ? 'Sửa xã/phường' : 'Thêm xã/phường'}
        open={communeModalVisible}
        onCancel={() => setCommuneModalVisible(false)}
        onOk={() => communeForm.submit()}
      >
        <Form form={communeForm} onFinish={handleCommuneSubmit} layout="vertical">
          <Form.Item name="code" label="Mã" rules={[{ required: true, message: 'Vui lòng nhập mã' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="name" label="Tên xã/phường" rules={[{ required: true, message: 'Vui lòng nhập tên' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="branch_office_id" label="Phòng giao dịch" rules={[{ required: true, message: 'Vui lòng chọn phòng giao dịch' }]}>
            <Select placeholder="Chọn phòng giao dịch">
              {branchOffices.map(bo => (
                <Select.Option key={bo.id} value={bo.id}>{bo.name} - {bo.province_name}</Select.Option>
              ))}
            </Select>
          </Form.Item>
        </Form>
      </Modal>

      {/* VILLAGE MODAL */}
      <Modal
        title={editingVillage ? 'Sửa thôn/bản' : 'Thêm thôn/bản'}
        open={villageModalVisible}
        onCancel={() => setVillageModalVisible(false)}
        onOk={() => villageForm.submit()}
      >
        <Form form={villageForm} onFinish={handleVillageSubmit} layout="vertical">
          <Form.Item name="code" label="Mã" rules={[{ required: true, message: 'Vui lòng nhập mã' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="name" label="Tên thôn/bản" rules={[{ required: true, message: 'Vui lòng nhập tên' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="commune_id" label="Xã/Phường" rules={[{ required: true, message: 'Vui lòng chọn xã/phường' }]}>
            <Select placeholder="Chọn xã/phường">
              {communes.map(c => (
                <Select.Option key={c.id} value={c.id}>{c.name} - {c.branch_office_name}</Select.Option>
              ))}
            </Select>
          </Form.Item>
          <Form.Item
            name="disbursement_day"
            label="Ngày giải ngân"
            rules={[
              { required: true, message: 'Vui lòng nhập ngày giải ngân' },
              { type: 'number', min: 1, max: 31, message: 'Ngày phải từ 1-31' }
            ]}
          >
            <InputNumber min={1} max={31} style={{ width: '100%' }} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
};

export default LocationManagement;